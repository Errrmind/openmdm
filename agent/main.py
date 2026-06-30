#!/usr/bin/env python3
"""
OpenMDM Agent - Production Systemd Daemon
"""
import time
import json
import logging
from pathlib import Path

try:
    from .config import load_config
    from .comms import send_heartbeat, register_device, fetch_policies
    from .policies import POLICY_MAP
except ImportError:
    import sys
    sys.path.append(str(Path(__file__).parent))
    from config import load_config
    from comms import send_heartbeat, register_device, fetch_policies
    from policies import POLICY_MAP

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("openmdm-agent")

CONFIG = load_config()

POLICY_MAP = {
    "encryption": __import__("policies.encryption", fromlist=["EncryptionPolicy"]).EncryptionPolicy,
    "password": __import__("policies.password", fromlist=["PasswordPolicy"]).PasswordPolicy,
    # ... other policies
}

def main():
    logger.info("OpenMDM Agent starting...")
    # Register on start
    register_device(CONFIG)
    
    while True:
        try:
            send_heartbeat(CONFIG)
            policies = fetch_policies(CONFIG)
            for p in policies:
                if p["name"] in POLICY_MAP:
                    policy = POLICY_MAP[p["name"]]()
                    policy.apply()
                    logger.info(f"Applied policy: {p['name']}")
            time.sleep(CONFIG.get("heartbeat_interval", 60))
        except Exception as e:
            logger.error(f"Agent error: {e}")
            time.sleep(30)

if __name__ == "__main__":
    main()
