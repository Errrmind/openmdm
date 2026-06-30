#!/usr/bin/env python3
"""Agent Config Loader"""
import json
from pathlib import Path

def load_config():
    config_path = Path("/etc/openmdm/agent.json")
    if config_path.exists():
        with open(config_path) as f:
            return json.load(f)
    return {
        "server_url": "https://localhost:8443",
        "device_token": "dev-token-1234",
        "heartbeat_interval": 60,
        "checkin_interval": 300
    }
