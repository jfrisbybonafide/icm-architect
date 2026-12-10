// Stealth spike: can a macOS overlay window stay invisible to screen sharing?
// Build & run:  ./run.sh
import Cocoa

final class Panel: NSPanel {
    override var canBecomeKey: Bool { true }
}

final class AppDelegate: NSObject, NSApplicationDelegate {
    var panel: Panel!
    var status: NSTextField!

    func applicationDidFinishLaunching(_ note: Notification) {
        panel = Panel(
            contentRect: NSRect(x: 200, y: 300, width: 460, height: 280),
            styleMask: [.titled, .closable, .resizable, .nonactivatingPanel, .utilityWindow],
            backing: .buffered, defer: false)
        panel.title = "Stealth Test"
        panel.level = .floating                       // stays above Zoom/Meet/Teams
        panel.isFloatingPanel = true
        panel.hidesOnDeactivate = false
        panel.collectionBehavior = [.canJoinAllSpaces, .fullScreenAuxiliary]
        panel.sharingType = .none                     // <- the thing we're testing
        panel.backgroundColor = NSColor.systemRed.withAlphaComponent(0.92)

        let v = NSView(frame: panel.contentLayoutRect)
        v.autoresizingMask = [.width, .height]

        let big = NSTextField(wrappingLabelWithString:
            "IF THE OTHER PERSON CAN SEE THIS RED BOX,\nHIDING FAILED.")
        big.font = .boldSystemFont(ofSize: 20)
        big.textColor = .white
        big.alignment = .center
        big.frame = NSRect(x: 20, y: 150, width: 420, height: 90)

        let os = ProcessInfo.processInfo.operatingSystemVersionString
        status = NSTextField(labelWithString: "")
        status.textColor = .white
        status.frame = NSRect(x: 20, y: 110, width: 420, height: 22)

        let osLabel = NSTextField(labelWithString: "macOS \(os)")
        osLabel.textColor = .white
        osLabel.frame = NSRect(x: 20, y: 85, width: 420, height: 20)

        let toggle = NSButton(checkboxWithTitle: "Hide from screen capture",
                              target: self, action: #selector(toggleHide(_:)))
        toggle.state = .on
        toggle.frame = NSRect(x: 20, y: 50, width: 260, height: 24)

        let quit = NSButton(title: "Quit", target: NSApp,
                            action: #selector(NSApplication.terminate(_:)))
        quit.frame = NSRect(x: 360, y: 15, width: 80, height: 30)

        [big, status, osLabel, toggle, quit].forEach { v.addSubview($0) }
        panel.contentView = v
        updateStatus()
        panel.orderFrontRegardless()
    }

    @objc func toggleHide(_ sender: NSButton) {
        panel.sharingType = sender.state == .on ? .none : .readOnly
        updateStatus()
    }

    func updateStatus() {
        status.stringValue = panel.sharingType == .none
            ? "Mode: HIDDEN (sharingType = none)"
            : "Mode: VISIBLE (control test - should appear on share)"
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.accessory)   // no Dock icon, like the real copilot
let delegate = AppDelegate()
app.delegate = delegate
app.run()
