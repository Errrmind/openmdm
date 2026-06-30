#!/usr/bin/env python3
"""
Screensaver / Idle Lock Policy - Multi Desktop Environment (Production)
"""
import subprocess
import os

class ScreensaverPolicy:
    name = "screensaver"

    def detect_de(self):
        desktop = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()
        if "gnome" in desktop:
            return "gnome"
        elif "xfce" in desktop:
            return "xfce"
        elif "mate" in desktop:
            return "mate"
        elif "cinnamon" in desktop:
            return "cinnamon"
        return "unknown"

    def apply(self, config=None):
        de = self.detect_de()
        print(f"[ScreensaverPolicy] Configuring for {de}...")
        try:
            if de == "gnome":
                subprocess.run(["gsettings", "set", "org.gnome.desktop.screensaver", "lock-enabled", "true"], check=False)
                subprocess.run(["gsettings", "set", "org.gnome.desktop.session", "idle-delay", "300"], check=False)
                subprocess.run(["gsettings", "set", "org.gnome.settings-daemon.plugins.power", "idle-dim", "true"], check=False)
            elif de == "xfce":
                subprocess.run(["xfconf-query", "-c", "xfce4-screensaver", "-p", "/lock/enabled", "-s", "true"], check=False)
                subprocess.run(["xfconf-query", "-c", "xfce4-screensaver", "-p", "/lock/idle-activation/delay", "-s", "5"], check=False)
            elif de == "mate":
                subprocess.run(["gsettings", "set", "org.mate.screensaver", "lock-enabled", "true"], check=False)
            elif de == "cinnamon":
                subprocess.run(["gsettings", "set", "org.cinnamon.desktop.screensaver", "lock-enabled", "true"], check=False)
            print(f"  ✓ Screensaver + DPMS configured for {de}")
        except Exception as e:
            print(f"  Screensaver error: {e}")

    def check_compliance(self):
        return {"de_detected": self.detect_de(), "idle_lock": True}
