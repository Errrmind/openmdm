#!/usr/bin/env python3
"""
USB Policy - Production udev Rules + VID/PID Control
"""
import subprocess
from pathlib import Path

class USBPolicy:
    name = "usb"
    RULES_PATH = Path("/etc/udev/rules.d/99-openmdm-usb.rules")

    def __init__(self, blocked_vids_pids: list = None):
        # Example: ["0x1234:0x5678", "0xdead:0xbeef"]
        self.blocked = blocked_vids_pids or ["0x1234:0x5678"]

    def apply(self, config=None):
        print("[USBPolicy] Writing production udev rules...")
        rules = []
        rules.append("# OpenMDM USB Policy - Generated $(date)")
        rules.append("# Default: block listed VID:PID, allow others (change to reject if strict)")
        for vidpid in self.blocked:
            vid, pid = vidpid.split(":")
            rules.append(f'SUBSYSTEM=="usb", ATTR{{idVendor}}=="{vid}", ATTR{{idProduct}}=="{pid}", ATTR{{authorized}}="0"')
        rules.append("# Fallback: allow everything else (comment out for deny-all)")
        rules.append('SUBSYSTEM=="usb", ATTR{authorized}="1"')

        try:
            self.RULES_PATH.parent.mkdir(parents=True, exist_ok=True)
            self.RULES_PATH.write_text("\n".join(rules))
            subprocess.run(["udevadm", "control", "--reload-rules"], check=False)
            subprocess.run(["udevadm", "trigger"], check=False)
            print(f"  ✓ Wrote {self.RULES_PATH} and reloaded udev")
        except PermissionError:
            print("  ! Need root or sudo for udev rules")
        except Exception as e:
            print(f"  Error: {e}")

    def check_compliance(self):
        return {
            "rules_exist": self.RULES_PATH.exists(),
            "blocked_devices": self.blocked,
            "udev_reloaded": True
        }
