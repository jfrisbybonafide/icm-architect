# Stealth spike (macOS)

**Goal:** prove a floating overlay can be on *your* screen but invisible to the
people you're sharing with, **before** building anything else.

## Run it (5 min)
1. Install the command line tools once: `xcode-select --install`
2. `cd spikes/stealth-test-macos && ./run.sh`
3. A red floating box appears. It says "if they can see this, hiding failed."

## Test (needs a second device as the viewer: phone, another laptop, or a coworker)
For each app, start a meeting, join as the viewer from the other device, and
**share your entire screen** (the hard case) and then a **single window**.
Look at the viewer's screen. Then untick "Hide from screen capture" — the box
**should** now appear for the viewer (proves the test itself is valid).

| Capture | Entire screen: hidden? | Single window: hidden? | Control (unticked) visible? |
|---|---|---|---|
| Zoom desktop app |  |  |  |
| Google Meet in Chrome |  |  |  |
| Google Meet in Safari |  |  |  |
| Microsoft Teams |  |  |  |
| Slack huddle |  |  |  |
| Screenshot (Cmd-Shift-3) |  |  |  |
| Screen recording (Cmd-Shift-5) |  |  |  |

Also record: macOS version (shown in the box), and each app's version.

## Decision
- **Hidden in Zoom + Meet + Teams full-screen share** → green light, build on Tauri
  (its "content protected" window option is this same setting).
- **Hidden in some, not others** → we look at per-app workarounds before committing.
- **Visible everywhere** → stop; rethink (e.g. phone/iPad companion view).

## Results (first run)
macOS 27 (build 26A428), MacBook Air.

| Capture | Entire screen | Control (unticked) visible? |
|---|---|---|
| Zoom desktop | ✅ hidden | ✅ yes |
| Google Meet | ✅ hidden | ✅ yes |
| Teams | not tested (not used) | — |

**Verdict: GREEN LIGHT.** Re-run this spike after every macOS / Zoom / Chrome
major update — it is our regression check for stealth.
