# Orchestration Plan: building Meeting Copilot autonomously, cheaply

## Where to run it
Run **Claude Code locally on the Mac** (personal account, Max plan recommended).
Sessions must be able to run `xcodebuild`, the tests and the app itself. A cloud
container can't build a macOS app.

## Roles
- **Orchestrator:** one long-lived, low-cost session. Model **`claude-sonnet-5-5`**.
  It never writes feature code. It reads `docs/STATUS.md`, picks the next milestone,
  launches one worker session at a time with the model named below, checks the
  result against the acceptance checks, updates STATUS.md, and stops at
  **human checkpoints**.
- **Workers:** one fresh session per milestone (or sub-task). They start with
  empty context and read only the files listed for them. When a worker finishes,
  it ends; nothing carries over except the repo and docs.
- **Reviewer:** a short session after the risky milestones. It reads the diff,
  not the whole repo.

**How to launch a worker** (either way works):
- Headless CLI, run one after another:
  ```bash
  claude -p --model <model-id> "$(cat docs/prompts/Mx.md)"
  ```
- Or the Agent tool with a `model` override. Run workers sequentially, never in
  parallel. Concurrency only raises peak usage.

## Token-saving rules (put these in every worker prompt)
1. Read only the SPEC sections listed. Never read the whole repo; use grep/glob
   to find code.
2. Don't re-read files you just edited. Don't paste large outputs; use
   `| tail -50`.
3. Commit small and often. End the session once the acceptance checks pass and
   `docs/milestones/Mx.md` is written.
4. If stuck after 2 failed attempts at the same problem, stop and write
   `docs/BLOCKED.md`. The orchestrator escalates the model or asks the human.
5. Tests are short XCTest units; no giant fixtures pasted into the context.

## Model escalation ladder
`claude-haiku-5-5` → `claude-sonnet-5-5` → `claude-opus-5-5` → `claude-fable-5-2`
(the last only for a blocked milestone, and only if available on the plan).
Escalate one step per BLOCKED event.

## Session plan

| # | Milestone | Worker model | Reads (SPEC sections) | Human checkpoint after? |
|---|---|---|---|---|
| S0 | M0 skeleton + stealth panel | sonnet-5-5 | §0, §2 F1 + F10 + hotkeys, §3 | **Yes**: rerun the stealth checklist in Zoom/Meet |
| S1 | M1 audio + transcript | **opus-5-5** | §2 F2, §3, §5 | **Yes**: 10-min real call |
| R1 | Review M1 | sonnet-5-5 | git diff of M1 | no |
| S2 | M2 LLM client + Ask | sonnet-5-5 | §2 F4 (format only), §3 LLM, §4 | no |
| S3 | M3 Teleprompter | **opus-5-5** | §2 F3, §3 Embeddings, §5 | **Yes**: read a script aloud |
| R3 | Review M3 | sonnet-5-5 | git diff of M3 | no |
| S4 | M4 playbooks + setup sheet | sonnet-5-5 | §1, §2 F7 (local part) | no |
| S5 | M5 library + retrieval | **opus-5-5** | §1.4, §2 F9 (local part), §3 Data/Embeddings | **Yes**: load the Bonafide pack and a repo |
| S6 | M6 auto answers, detours, terms | sonnet-5-5 | §2 F3 (adaptation), F4, F6 | **Yes**: mock client call |
| S7 | M7 screen read | sonnet-5-5 | §2 F5 | no |
| S8 | M8 connectors | sonnet-5-5 | §1.4, §2 F7, F9 (connectors), §3 LLM | **Yes**: Google sign-in, real calendar |
| S9 | M9 after call + memory | sonnet-5-5 | §2 F8, F8b | **Yes**: real call end to end |
| S10a | M10 perf + hardening | sonnet-5-5 | §5, §2 F10 | no |
| S10b | M10 docs/README/user guide | **haiku-5-5** | docs/milestones/* | **Yes**: final acceptance |

At a human checkpoint, the orchestrator writes `docs/CHECKPOINT.md` with exact
steps to run (commands, what to look for, a pass/fail checklist) and stops. The
human replies pass, or fail plus notes, then the orchestrator continues or opens a
fix session (same model as the milestone).

## Worker prompt template (`docs/prompts/Mx.md`)
```
You are building milestone Mx of Meeting Copilot (native macOS, Swift 6).
Read first: CLAUDE.md, docs/STATUS.md, docs/milestones/M(x-1).md.
Read these SPEC sections only: <list>. Do not read other docs.

Goal: <milestone goal from SPEC §6>
Deliverables: <bullets from SPEC §6>
Acceptance checks you must run yourself: <build, tests, automated checks>
Human-only checks (do not attempt; list them in docs/milestones/Mx.md): <list>

Rules: follow the token-saving rules in ORCHESTRATION.md. Small commits with
conventional messages. If blocked after 2 attempts, write docs/BLOCKED.md and stop.
Finish by writing docs/milestones/Mx.md (built / how to test / known issues /
next-step notes, <= 60 lines) and updating docs/STATUS.md.
```

## Files the orchestrator maintains
- `docs/STATUS.md`: milestone table (todo / in progress / blocked / done),
  last session, next action.
- `docs/prompts/Mx.md`: generated from the template before each worker run.
- `docs/milestones/Mx.md`: written by workers.
- `docs/CHECKPOINT.md`, `docs/BLOCKED.md`: present only while waiting on the human.

## Rough budget
About 14 worker sessions plus 2 reviews plus the orchestrator. On a Max plan
that's several days to a few weeks of wall-clock time, depending on usage limits
and how fast checkpoints get done. No per-token billing.
