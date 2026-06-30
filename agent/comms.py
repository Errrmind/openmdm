#!/usr/bin/env python3
"""HTTP Client to Server - Production"""
import requests
import json

def send_heartbeat(config):
    url = f"{config['server_url']}/api/devices/heartbeat"
    payload = {"uuid": "local-uuid", "status": "online"}
    try:
        r = requests.post(url, json=payload, headers={"X-API-Key": config.get("device_token")}, timeout=10)
        return r.json()
    except Exception as e:
        print(f"Heartbeat failed: {e}")
        return None

def register_device(config):
    # Similar POST to /register
    pass

def fetch_policies(config):
    url = f"{config['server_url']}/api/policies"
    try:
        r = requests.get(url, headers={"X-API-Key": config.get("device_token")}, timeout=10)
        return r.json() if r.ok else []
    except:
        return []
