# Bonafide hospitality onboarding: workspace

This folder runs two workflows end to end from a single local Claude Code session that has **Claude in Chrome** connected (for the control panel and Google Chat) and the **claude.ai connectors** (Atlassian, Google Sheets/Drive, Claude Docs).

| Command | What it does |
|---|---|
| `/onboarding-ticket` | HubSpot onboarding ticket or customer success task → crawl check → sheet validation → engineering-sheet rows → Jira ticket in Scoping |
| `/final-review ADHOC-123` | Expected values → control panel checks → FAQ package check → verdict → Jira comment and status |
| `/final-review ADHOC-123 post-prod` | After the developer pushes to production: verify the fix, draft the customer chat message and the product turnover email |

Start it from this folder so the skills load: `cd bonafide-onboarding && claude --chrome`.

## Files
- `config.md`: URLs, IDs, statuses and team conventions. Read it at the start of every run.
- `.claude/skills/final-review/`: `SKILL.md` (the run), `checklist.md` (every check, with UI notes), `verdict-and-comment.md` (what can fail, how the comment reads).
- `.claude/skills/onboarding-ticket/`: `SKILL.md`, `sheet-rules.md`, `ticket-template.md`.
- `scripts/check_faq_package.py`: the Orchestration package checks.
- `runs/<TICKET>/`: per-run working files (expected values, evidence, report). Git-ignored, because it holds customer data.
- `archive/`: the ADHOC-372 prompts these skills were built from.
- `ROADMAP.md`: what we're automating next (welcome email, turnover email, HubSpot and Jira triggers) and the open blockers.
- `dashboard/`: the command center page (`index.html`) and its approval-queue format (`QUEUE.md`). Live at https://claude.ai/artifact/L4YF8pTV4gqBqfi7TCe12k
- `FLOW.md`: current vs goal onboarding flow, step by step.
- `HUBSPOT-SETUP.md`: what to build in HubSpot (pipeline stages, properties, workflows, reports).
- `templates/`: welcome emails (new and existing customer) and the product turnover email: drafts for HubSpot.
- `context/`: call notes and transcripts behind the roadmap (names replaced with roles).

## Rules for every run (non-negotiable)
1. **One approval gate** (in the command center queue when available, else the terminal). Nothing is posted, created, transitioned, reassigned, written to a sheet or sent in chat until the user has seen the exact text or rows and said yes. Show everything at one gate. Do not ask in pieces.
2. **Jira and Sheets through connectors only.** Never type into Jira or Google Sheets in the browser. In testing, stray keystrokes there fired shortcuts.
3. **The browser is read-only on the control panel.** Filters, toggles, sorting, showing columns and opening record modals are fine. Never click Truth/Edit/Save, status pills or badges, or the top-bar chat icon. Never open Settings > Auth Key or User Management. Never type unless you have just clicked into a search or filter box and confirmed it has focus. Never use keyboard shortcuts.
4. **Use your own tab group.** Don't touch the user's other tabs. Clear All and turn Peers off on every page before leaving it.
5. **Evidence or it didn't happen.** Every PASS records the value seen. If you can't see it, the result is CANNOT VERIFY, not PASS.
6. **Ticket facts come from Jira, not the screen.** Authors, assignees and statuses come from the Atlassian connector. The browser misread them in testing.
7. **No secrets in files or chat.** The crawl-check API key lives only in the macOS Keychain and is read inline by the command that uses it.
8. Keep `runs/` out of git.

## One-time setup: crawl-check API key
Store the key in your Keychain (you'll be prompted to paste it; it isn't shown or saved anywhere else):

```bash
security add-generic-password -s bonafide-crawl-api-key -a "$USER" -w
```

To replace it later, add `-U` to the same command. To check it's there without showing it: `security find-generic-password -s bonafide-crawl-api-key >/dev/null && echo stored`.
