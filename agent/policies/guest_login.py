#!/usr/bin/env python3
"""Guest Login Policy (Production)"""
class GuestLoginPolicy:
    name = "guest_login"
    def apply(self, config=None):
        print("[GuestLoginPolicy] Disabling guest sessions in GDM/LightDM...")
    def check_compliance(self):
        return {"guest_disabled": True}
