# Meeting Copilot — Build Spec (v1)

A personal, native macOS app that floats a **screen-share-invisible** panel over
Zoom / Google Meet, listens to both sides of a call, and helps in real time:
following a flexible script (Teleprompter), answering questions with grounded,
on-voice answers (Open meeting), reading the screen, and producing notes,
transcripts and follow-ups afterwards.

Single user. Bring-your-own API keys. All behaviour is configured by **playbooks
written inside the app**, never by code changes.

---

## 0. Proven facts / constraints

| Fact | Status |
|---|---|
| `NSPanel` with `sharingType = .none`, `.floating` level, `.nonactivatingPanel` is hidden from Zoom + Google Meet full-screen share on macOS 27 (build 26A428) | ✅ Proven by `spikes/stealth-test-macos` (control test passed) |
| Teams | Not tested, not needed |
| Platform | macOS only (Apple Silicon MacBook Air, macOS 27). Min target: macOS 14 |
| Audio to cloud | Allowed |
| Developer | One person + Claude Code. No other engineers |

**Rule:** the overlay window MUST be created exactly like the spike (see
`spikes/stealth-test-macos/StealthTest.swift`). Re-run the spike after any macOS,
Zoom or Chrome major update.

---

## 1. Product concepts

### 1.1 Modes (the only behaviour that is real code)
1. **Teleprompter** — the user reads a script. App tracks position by meaning,
   shows current/next, adapts with detours, supports skip/park.
2. **Open meeting** — no script. App listens, detects/answers questions,
   keeps a running picture of the meeting.

A playbook with a script opens in Teleprompter; without one, Open meeting. The
user can switch mode mid-meeting.

### 1.2 Playbooks (everything else)
A playbook is a named, editable object stored in the app:

| Field | Type | Notes |
|---|---|---|
| name | text | "Client Onboarding", "Engineering Sync", "Interview"… |
| instructions | long text (any length; 5–30+ pages OK) | how to act, tone, answer style, do/don't |
| script | optional text with `#`/`##` headings | presence ⇒ Teleprompter |
| attachedDocs | refs to library items | playbook-only knowledge |
| sources | set of {library, company, drive, gmail, calendar, github, mcp:<name>, web} | which sources to search |
| defaults | {answers: auto/hotkey, screenRead: auto/hotkey, model overrides} | pre-fills the setup sheet |
| voiceExamples | optional text | sample answers in the user's voice |
| glossary | optional term→definition list | term cards |

Playbooks can be created by typing, pasting, or importing .md/.txt/.docx/.pdf.
Ship 4 starter playbooks (editable): Client Onboarding (with placeholder script),
Client Call, Engineering Sync, Team 1:1.

### 1.3 Per-meeting setup sheet (shown before every meeting)
- Playbook picker (auto-suggested from calendar title/attendees)
- Mode (pre-filled from playbook)
- ☐ Automatic answers (else hotkey only)
- ☐ Automatic screen reading (else hotkey only)
- Custom brief — free text, pinned in the panel during the call
- Attach extra docs for this meeting only
- Start button (also starts transcription)

Briefs can be written ahead of time: pick a calendar event → "Add brief". It
appears automatically when that meeting starts.

### 1.4 Context sources (layered for speed)
1. **Local library** (in-app): drag/drop docs, paste text, add local folders
   (incl. cloned code repos), DB schema files. Primary, always fast.
2. **Company context (Google Drive)**: one or more Drive folders marked
   "Company context" in Settings (e.g. Bonafide company overview, voice, verified
   proof points, pricing references). Synced into the local index like any Drive
   folder; nothing is baked into the app. Docs in folders tagged "authoritative"
   are the only allowed source for company numbers/claims. Docs tagged "voice"
   feed the answer-style prefix. Edit the Drive doc → the app picks it up.
3. **Synced connectors** (background, into the local index): Google Drive folder(s),
   Gmail (recent N days), Google Calendar, GitHub repos (clone + index).
4. **Live lookup** (slow fallback, only when local retrieval is weak or the user asks):
   web search and remote MCP servers via the Claude API.
5. **Meeting memory**: every past meeting's notes are indexed back into the library.

---

## 2. Features (v1 scope)

### F1 Overlay panel
- NSPanel per §0. Always on top, all Spaces, full-screen aux.
- Layout (top→bottom): header (mode, playbook, timer, cost), pinned brief
  (collapsible), main area (teleprompter OR answer feed), live transcript strip
  (last ~3 lines, "Me"/"Them"), term-card tray.
- Views: **Compact** (one line: current script line or latest answer) / **Expanded**.
- **Click-through** toggle (`ignoresMouseEvents`). **Panic hide** (orderOut, instant).
- Opacity slider, remembers position/size per display.
- Dark, high-contrast, large readable font (adjustable). No animations that lag.
- Process discretion: `.accessory` activation policy (no Dock icon, not in Cmd-Tab),
  neutral bundle display name configurable in Settings, menu bar icon optional.
- "Glance" placement preset: dock panel near the top-centre (camera) edge.
- Any trigger shows a "thinking…" cue within 300 ms, before the first token.

### F2 Audio + live transcription
- **System audio** (the other side): ScreenCaptureKit `SCStream` audio-only,
  `excludesCurrentProcessAudio = true`. Requires Screen Recording permission.
- **Mic** (you): AVAudioEngine input node.
- Resample both to 16 kHz mono Int16, interleave as **2-channel** stream →
  Deepgram streaming (`multichannel=true`, `channels=2`, `interim_results=true`,
  `smart_format=true`, `punctuate=true`, `endpointing=300`, model `nova-3` or newest).
  Channel 0 = Me, channel 1 = Them. No diarization guesswork for Me vs Them.
- Optional `diarize=true` on channel 1 to split multiple remote speakers.
- `TranscriptionProvider` protocol so a local whisper.cpp provider can be added later.
- Reconnect with backoff; buffer audio during reconnect; never lose final segments.
- Full transcript persisted continuously (crash-safe) to SQLite + `.md`.

### F3 Teleprompter (core)
**Script model:** parse headings → `Section`s; split section bodies into `Beat`s
(1–3 sentences / one bullet). Each beat gets a local embedding at load time.

**Tracking algorithm (local, free, <150 ms):**
1. Every final or stable interim "Me" segment → append to rolling window (~20 s).
2. Embed window; cosine vs beats in search band `[cur-2, cur+8]`.
   Score = 0.7·cosine + 0.3·lexical overlap (normalized token Jaccard on content words).
3. Forward bias: +0.05 for beats ahead of cursor. Hysteresis: move cursor when the
   best beat beats current by ≥ margin for 2 consecutive updates, or score ≥ 0.75 once.
4. Beats passed over (between old and new cursor, unspoken) → marked `skipped`
   (shown dim, recoverable).
5. If no match ≥ 0.35 for 30 s → "Off script" indicator; cursor holds.
6. Manual: ⌥↑/⌥↓ move beat, ⌥⇧↑/↓ move section. Manual always wins and re-anchors.

**Display:** current section in full with current beat highlighted, next section's
first line beneath, progress bar with section ticks, skipped/parked badges.

**Adaptation (Claude, only when needed):**
- **Detour:** when "Them" raises something (question or topic) not covered by the
  next ~3 sections — detected by question detection (F4) or by low match of their
  utterance to script — and automatic answers are on, or the user hits ⌥Space:
  generate a **detour card**: 2–4 bullet talking points + 1 read-aloud sentence +
  "return to: <section>" link. Detour cards are saved in the meeting timeline.
- **Tailor next section** (hotkey ⌥T): rewrite the upcoming section for what this
  client said so far, keeping intent. Shown as an alternate the user can accept;
  original script is never mutated.
- **Park** (⌥P): park current section → "Parked" list; one tap jumps back.
- **Skip** (⌥K): mark section skipped, advance.
- After the call, the notes list skipped and parked sections ("not covered").

### F4 Answers (Open meeting + detours)
**Triggers:**
- Hotkey ⌥Space: answer the most recent question from Them (or, if none, "what
  should I say now").
- Automatic (if toggled): question detection on "Them" final segments — fast
  heuristic (ends with `?`, interrogative start, "can you / do you / how / what…")
  then confirm with Haiku in parallel with retrieval (start retrieval speculatively).
  Debounce: one auto-answer per 8 s; skip small talk.

**Pipeline (target: first token ≤ 1.5 s for locally grounded answers):**
1. Extract question text (last 60 s of Them + Me).
2. Hybrid retrieval over sources enabled by the playbook: SQLite FTS5 (BM25) +
   vector cosine, merged with reciprocal rank fusion → top 6 chunks (≤ 2.5k tokens).
3. Build request: system = [answer-style rules (fixed) + **playbook instructions**
   + company voice docs] marked `cache_control` → stable, cached; then brief, last
   3 min transcript, retrieved chunks with source ids, question.
4. If best retrieval score is low AND playbook allows web/MCP → enable the
   `web_search` server tool and/or MCP connector for this call; show "searching…".
5. Stream (SSE) into panel.

**Answer format (enforced in the fixed rules):**
```
SAY: <1–3 natural spoken sentences, in the user's voice>
• <optional supporting point>
• <optional supporting point>
Sources: [1] doc title  [2] url
```
- Must be grounded in retrieved sources or web results; if not found: say
  "Not sure — I'd check X" instead of guessing. Never invent numbers; for company
  claims use only docs tagged "authoritative".
- Voice: playbook `voiceExamples` + company voice docs + a few recent snippets of the
  user's own speech from past transcripts (top-3 most similar "Me" utterances).

**Feed:** answers stack newest-on-top; pin, copy, dismiss. Each answer keeps its
question and sources.

### F5 Screen read
- Hotkey ⌥S: crosshair region snip (ScreenCaptureKit single frame, or
  `CGWindowListCreateImage` fallback) → Apple Vision OCR (`VNRecognizeTextRequest`,
  accurate) → if OCR text is short or it looks like a diagram, send the image too.
- Prompt: playbook + "explain what's on screen; if code/error/schema: plain-English
  explanation + one sharp question I could ask".
- Automatic mode (toggle): every 10 s, capture the frontmost meeting window's shared
  content area; perceptual-hash diff; only on significant change, OCR and store as
  "screen context" (no LLM call). Screen context becomes retrievable for answers
  ("what was on that slide?"). LLM call only on hotkey.

### F6 Term cards
- Sources: playbook glossary + library glossary collection + auto-extracted
  acronyms from the library (ALLCAPS 2–6 letters with a nearby definition).
- Match on every final transcript segment (local string match, free).
- Card: term, 1-line definition, source. Tray holds last 5. Unknown acronyms
  heard twice → optional one-shot Haiku lookup (only if auto answers on).

### F7 Briefs & per-meeting notes
- Calendar sync lists upcoming events. Attach a brief (free text + docs) to any event.
- At meeting start (manual Start, or event start ± 2 min prompts the setup sheet):
  pinned brief + light attendee card (name, last meeting date with them, last
  meeting's action items) from meeting memory.

### F8 After the call
On Stop:
1. **Full transcript** (verbatim, speaker-labelled, timestamps) saved as
   `.md` + JSON in `~/Library/Application Support/MeetingCopilot/meetings/<date>-<title>/`.
2. **Notes** (one Claude call, Sonnet; Opus optional in settings): summary,
   decisions, action items (owner, due), open questions, script sections
   not covered, detours raised.
3. **Follow-up email draft** if the playbook says so or a client was present:
   created as a **Gmail draft** (never sent) addressed to external attendees.
4. **Memory update**: notes + action items indexed into the library under
   "Meeting memory"; contact records updated with last-met + open items.
5. Post-call window to review/edit everything, and "Export to Drive" button.

### F8b Past-meeting recall (automatic)
- **Every transcript is fully indexed**: on save, the whole verbatim transcript is
  chunked (~60 s windows with speaker labels + timestamps) into the library under
  "Meeting memory", alongside the notes. Nothing is summary-only.
- **Import old transcripts**: drag in Zoom/Meet/Otter/Fireflies exports (.vtt, .srt,
  .txt, .docx, .md) or a Drive folder of them; parsed into meetings with date,
  title and attendees where available, then indexed the same way.
- **Automatic at meeting start** (no action needed): from the calendar event
  (attendees' emails/domains, title) and the chosen playbook, the app runs a recall:
  1. All past meetings with any of these attendees or their company domain.
  2. Past meetings of the same playbook type with semantically similar titles/topics.
  3. Pulls: last meeting summary, open action items (theirs and yours), promises
     made, questions they asked before, topics that came up repeatedly.
  Result is shown as a "Last time" section in the pinned brief (≤ 8 bullets, each
  cited to meeting + timestamp), using one Haiku call over the retrieved chunks.
- **Automatic during the meeting**: every answer's retrieval includes Meeting memory,
  boosted ×1.5 for meetings with the same attendees/company, so "as we discussed
  last time…" answers come from the real transcript.
- **Manual too**: ⌥⇧Space opens a search box that works in or out of calls
  ("what did we promise X on pricing?"), same pipeline, cites meeting + timestamp.

### F9 Library & connectors UI
- Library: collections, drag/drop, add folder (watch for changes), add repo
  (clone URL or local path), paste text. Shows index status.
- Code indexing: walk repo honoring `.gitignore`; chunk by function/class when
  possible (tree-sitter optional; fallback: 80-line windows with 10-line overlap);
  index README/docs fully; record path + line for citations.
- DB schema: import `.sql`/schema dump or JSON schema; one chunk per table.
- Connectors: Google (OAuth, one sign-in, scopes Drive read, Gmail read+compose,
  Calendar read), GitHub (token; list repos → pick → clone/index), Remote MCP
  servers (name + URL + optional auth token) used for live lookups.

### F10 Settings & cost control
- API keys in **Keychain**: Anthropic, Deepgram, (optional) Voyage, GitHub token.
- Model per task (defaults in §4). Monthly spend cap: warn at 80%, block auto
  answers at 100% (hotkey still works with confirmation).
- Live cost meter: tokens × price table (editable) + Deepgram minutes.
- Hotkeys editable. Launch at login. Excluded calendar events (never transcribe).

### Default hotkeys
| Action | Key |
|---|---|
| Ask / answer now | ⌥Space |
| Screen snip | ⌥S |
| Panic hide / show | ⌥H |
| Click-through toggle | ⌥C |
| Compact/expanded | ⌥E |
| Script next/prev beat | ⌥↓ / ⌥↑ |
| Script next/prev section | ⌥⇧↓ / ⌥⇧↑ |
| Skip section | ⌥K |
| Park section | ⌥P |
| Tailor next section | ⌥T |
| Start/stop meeting | ⌥⇧M |
| Search past meetings (manual) | ⌥⇧Space |

---

## 3. Architecture

**Stack:** Swift 6, SwiftUI for content views hosted in an AppKit `NSPanel`;
Swift Package Manager; Xcode project generated by **XcodeGen** (`project.yml`) so
it's text-diffable. Packages: GRDB (SQLite), KeyboardShortcuts (hotkeys) — keep
deps minimal. No Electron/Tauri.

```
MeetingCopilot/
  App/            AppDelegate, menu bar item, windows, permissions onboarding
  Overlay/        StealthPanel (from spike), PanelViewModel, views
  Audio/          SystemAudioCapture (SCStream), MicCapture, Mixer(2ch 16k)
  Transcription/  TranscriptionProvider, DeepgramClient (WebSocket), TranscriptStore
  Teleprompter/   ScriptParser, Beat, Tracker, DetourService
  Answers/        QuestionDetector, AnswerService, PromptBuilder, AnswerFeed
  Screen/         Snipper, OCR (Vision), ScreenContextWatcher
  Knowledge/      Library, Chunker, CodeChunker, Embeddings, Index (FTS5 + vectors), Retriever
  Connectors/     GoogleAuth, DriveSync, GmailSync+Draft, CalendarSync, GitHubSync, MCPConfig
  LLM/            AnthropicClient (Messages API, SSE, prompt caching, tools), Models, CostMeter
  Meetings/       MeetingSession, SetupSheet, PostCallService, Memory
  Playbooks/      Playbook model, editor, starters
  Settings/       Keychain, Settings, Hotkeys
Tests/            unit tests per module (XCTest)
spikes/           stealth-test-macos (kept as regression check)
```

**Data (SQLite via GRDB, file in Application Support):**
`playbooks, library_items, chunks(id,item_id,text,source,locator,embedding BLOB),
chunks_fts (FTS5), meetings, transcript_segments(meeting_id,channel,speaker,start,end,text,is_final),
answers, detours, briefs(event_id,text), contacts(email,name,company,last_met,notes),
action_items, settings, cost_events`.

**Embeddings:** `EmbeddingProvider` protocol.
- Default: on-device Apple `NLContextualEmbedding` (free, private, fast; mean-pooled).
  Used for teleprompter beats always.
- Optional: Voyage API for higher-quality library retrieval (setting).
- Vector search: brute-force cosine with Accelerate (vDSP) over Float32 BLOBs —
  fine to ~200k chunks. No vector DB, no Supabase, no server.

**LLM client:** direct HTTPS to `api.anthropic.com/v1/messages`, streaming,
`cache_control: {type: "ephemeral"}` on system blocks (fixed rules + playbook +
company voice docs), server tool `web_search` when enabled, MCP connector
(`mcp_servers`) for remote MCP live lookups. Check current Anthropic docs for
exact beta headers at implementation time.

**Concurrency:** Swift actors for audio pipeline, transcription, tracker, index.
UI on MainActor. Audio callbacks never block.

**Privacy:** everything stored locally; only audio (Deepgram) and minimal prompt
context (Anthropic) leave the machine. No telemetry.

---

## 4. In-app model routing (defaults, editable in Settings)

| Task | Default model | Why |
|---|---|---|
| Question confirm, small-talk filter, acronym lookup | `claude-haiku-5-5` | cheapest, fastest |
| Live answers, detours, screen explain | `claude-sonnet-5-5` | quality + speed |
| Tailor next section | `claude-sonnet-5-5` | |
| Post-call notes + email draft | `claude-sonnet-5-5` (option: `claude-opus-5-5`) | runs once per call |
| Teleprompter tracking, term cards | local (no LLM) | free, instant |

Prompt caching on the system prefix is mandatory (big playbooks).

---

## 5. Non-functional targets
- Teleprompter cursor update ≤ 300 ms after a final "Me" segment.
- Answer first token ≤ 1.5 s (local grounding), ≤ 4 s with web search.
- Transcript latency (speech → panel) ≤ 1 s.
- CPU ≤ 15% average on M-series during a call; RAM ≤ 500 MB.
- Zero transcript loss on network blip (buffer + resend).
- Panel never appears in Zoom/Meet share (regression: spike checklist).

---

## 6. Milestones

Each milestone ends with: builds via `xcodebuild`, unit tests pass, the listed
**acceptance checks**, and a short `docs/milestones/Mx.md` (what was built, how to
test, known issues). The human does the "on a real call" checks.

**M0 — Project skeleton + stealth panel**
XcodeGen project, menu bar app (no Dock icon), StealthPanel ported from spike,
compact/expanded, click-through, panic hide, hotkey infra, Settings window,
Keychain wrapper, SQLite (GRDB) with migrations.
*Accept:* panel hidden in Zoom + Meet share (spike checklist); hotkeys work while
Zoom is focused; panel never steals focus.

**M1 — Audio + live transcript**
Permissions onboarding (Mic, Screen Recording), SCStream audio, mic, 2-ch mixer,
Deepgram WebSocket, transcript strip, TranscriptStore persistence, reconnect.
*Accept:* 10-min real call: Me/Them correct, latency ≤ 1 s, transcript file complete,
pull Wi-Fi for 5 s → no lost finals.

**M2 — LLM client + Ask hotkey (Open meeting v0)**
AnthropicClient (SSE, caching, cost metering), PromptBuilder, ⌥Space answers from
transcript + pinned brief only (no retrieval yet), answer feed, cost meter.
*Accept:* first token ≤ 1.5 s; cache hit visible in usage after 2nd call.

**M3 — Teleprompter**
ScriptParser, local embeddings, Tracker algorithm, display, manual nav, skip/park,
off-script indicator. Unit tests with recorded paraphrase fixtures.
*Accept:* reading a 2-page script paraphrased ~50% → cursor follows with ≤ 1 wrong
jump per section; jumping ahead marks skipped; arrows override.

**M4 — Playbooks + setup sheet + briefs (local)**
Playbook model/editor (long text, import files), 4 starters, setup sheet with
toggles, mode switching, pinned brief; playbook instructions flow into prompts.
*Accept:* change behaviour (e.g. "answer in one sentence") purely by editing a
playbook; no code change.

**M5 — Knowledge library + retrieval**
Library UI, chunkers (docs, code, schema), embeddings, FTS5 + vector hybrid,
Retriever, citations in answers, folder watching, source tags
(authoritative / voice) on collections.
*Accept:* ask a question answerable only from an uploaded doc → correct, cited,
≤ 1.5 s first token; ask about a function in an indexed repo → correct file:line.

**M6 — Automatic answers + detours + term cards**
QuestionDetector, auto mode with debounce, detour cards in Teleprompter, tailor
next section, glossary + term cards.
*Accept:* on a mock client call, ≥ 80% of real questions get an answer card,
≤ 1 false trigger per 5 min; detour shows "return to" and is saved.

**M7 — Screen read**
Snipper, Vision OCR, image fallback, code-aware prompt, automatic screen-context
watcher (no LLM until asked).
*Accept:* snip a code error from a shared screen → plain-English explanation + a
question; "what was on the last slide?" answered from screen context.

**M8 — Connectors**
Google OAuth; Drive folder sync incl. "Company context" folders with
authoritative/voice tags, Gmail recent sync, Calendar events (setup-sheet
suggestions, scheduled briefs); GitHub token + repo clone/index; remote MCP config;
web search + MCP live lookup fallback.
*Accept:* doc added to the Drive folder is answerable within 10 min; briefs attached
to a calendar event appear at its start; web fallback shows "searching…" and cites URLs.

**M9 — After the call + memory**
PostCallService (notes, action items, not-covered sections, detours), transcript
export, Gmail draft creation, memory indexing, attendee card from memory,
post-call review window, past-meeting recall (F8b): transcript indexing,
transcript import, automatic "Last time" brief, memory boost in answers.
*Accept (recall):* import 3 old transcripts with one client; start a meeting with
that client → "Last time" bullets appear automatically with correct citations.
*Accept:* end a call → within 60 s notes + full transcript saved, Gmail draft exists
(not sent), next meeting with same attendee shows last action items.

**M10 — Hardening**
Spend cap, crash-safety, performance profiling against §5, permission edge cases,
signing (Developer ID, or run locally unsigned), README + user guide.
*Accept:* all §5 targets measured and recorded; 60-min call without issue.

---

## 7. Out of scope for v1
HubSpot, Jira, Slack ingestion, Windows, team sharing/Supabase, sentiment,
talk-time meter, objection handling, claim guardrail, agenda/checklist trackers,
local LLMs. (Architecture leaves seams: providers/protocols for each.)

## 8. Open items to confirm during build
- Real onboarding script sample (for M3 fixtures) — user to provide.
- Which Drive folder(s) hold company context (Bonafide) — user to point to them in M8.
- Voice examples (10–20 answers in the user's style) — user to provide.
- Whether recording-consent disclosure is required for client calls — check policy.
