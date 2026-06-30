#!/usr/bin/env python3
"""
Login Banner / Message Policy - Production (/etc/issue + motd + GDM)
"""
from pathlib import Path

class LoginMessagePolicy:
    name = "login_message"
    ISSUE = Path("/etc/issue")
    MOTD = Path("/etc/motd")

    def apply(self, config=None):
        print("[LoginMessagePolicy] Setting login banners...")
        banner = """
\n\033[1;31mWARNING: Authorized Access Only\033[0m
This system is monitored. Unauthorized access is prohibited.
All actions are logged. By continuing you agree to the Acceptable Use Policy.
\nOpenMDM Managed Device - Compliance enforced.
\n"""
        try:
            self.ISSUE.write_text(banner)
            self.MOTD.write_text("OpenMDM Policy Active | Encryption + USB + Password enforced\n")
            print("  ✓ Updated /etc/issue and /etc/motd")
            # GDM banner would go in /etc/gdm/custom.conf or dconf
        except PermissionError:
            print("  ! Root required for /etc/issue")
        except Exception as e:
            print(f"  Banner error: {e}")

    def check_compliance(self):
        return {
            "issue_set": self.ISSUE.exists(),
            "motd_set": self.MOTD.exists()
        }
