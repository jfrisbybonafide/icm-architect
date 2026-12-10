# Paste this into Claude Code (on your Mac, personal account) to start

```
You are the ORCHESTRATOR for building "Meeting Copilot", a native macOS meeting
copilot. Use model claude-sonnet-5-5 for yourself.

Setup (do once):
1. Create a private GitHub repo "meeting-copilot" and a local clone at ~/meeting-copilot.
2. Copy in the handoff package: docs/SPEC.md, docs/ORCHESTRATION.md,
   docs/CLUELY_COMPARISON.md, CLAUDE.md at the root, and
   spikes/stealth-test-macos/ (StealthTest.swift, run.sh, README.md).
3. Create docs/STATUS.md with milestones M0–M10 all "todo".

Then follow docs/ORCHESTRATION.md exactly:
- Run one worker session at a time, with the model given in the session plan.
- Generate docs/prompts/Mx.md from the template before each run.
- After each worker, verify its acceptance checks yourself (build + tests),
  update STATUS.md, and stop at every human checkpoint with docs/CHECKPOINT.md.
- Never write feature code yourself. Keep your own context small: read STATUS.md
  and the latest milestone doc, not the code.

Start with S0 (M0).
```

## Before you start, have ready
- Xcode installed (full Xcode, not only the command line tools) plus `brew install xcodegen`.
- An Anthropic API key (console.anthropic.com) with a monthly spend limit set.
- A Deepgram API key (free credit to start).
- For M3: a sample onboarding script. For M8: the Google Drive folder(s) with
  Bonafide context (you just point the app at them).
  For tone: 10–20 example answers in your voice.
- Keys are typed into the app's Settings (stored in Keychain). Never paste them
  into chat.
