# Meeting Copilot: rules for every Claude session

- Native macOS app, Swift 6, SwiftUI inside an AppKit NSPanel, XcodeGen, GRDB. No Electron or Tauri.
- Source of truth: docs/SPEC.md. Progress: docs/STATUS.md. Process: docs/ORCHESTRATION.md.
- The overlay window MUST match spikes/stealth-test-macos (NSPanel, sharingType = .none,
  .floating, .nonactivatingPanel, .accessory policy). Never change it without rerunning the spike.
- API keys only in Keychain. Never in code, logs, git, or prompts to the user.
- Build: `xcodegen && xcodebuild -scheme MeetingCopilot -destination 'platform=macOS' build test | tail -50`
- Read only the SPEC sections your prompt lists. Grep, don't browse. Small commits.
- Model IDs used by the app: claude-haiku-5-5, claude-sonnet-5-5, claude-opus-5-5.
  Check current Anthropic API docs for beta headers (MCP connector, web search) before using them.
- Blocked after 2 attempts → write docs/BLOCKED.md and stop.
