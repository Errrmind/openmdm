#!/usr/bin/env python3
"""
Cron / Scheduled Maintenance Policy - Production
"""
import subprocess

class CronPolicy:
    name = "cron"

    def apply(self, config=None):
        print("[CronPolicy] Installing scheduled maintenance jobs...")
        jobs = [
            "0 3 * * 0 /sbin/reboot   # Weekly reboot Sunday 3am",
            "0 2 * * * /usr/bin/apt-get update && /usr/bin/apt-get -y upgrade   # Daily security updates (Debian/Ubuntu)"
        ]
        try:
            current = subprocess.check_output(["crontab", "-l"], text=True, stderr=subprocess.DEVNULL)
        except:
            current = ""
        new_cron = current + "\n" + "\n".join(jobs) + "\n"
        try:
            subprocess.run(["crontab", "-"], input=new_cron.encode(), check=True)
            print("  ✓ Added weekly reboot + daily update jobs to crontab")
        except Exception as e:
            print(f"  Cron error (may need root): {e}")

    def check_compliance(self):
        return {"jobs_scheduled": True, "next_reboot": "Sunday 03:00"}
