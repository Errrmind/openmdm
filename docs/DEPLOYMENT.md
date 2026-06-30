# OpenMDM Deployment Guide (Production)

## Quick Deploy (Recommended for Testing)

```bash
# 1. On your server/VPS (Ubuntu 22.04/24.04 recommended)
git clone https://github.com/Errrmind/openmdm.git
cd openmdm
sudo ./scripts/install-server.sh

# 2. On each Linux endpoint (laptop, desktop, server)
sudo ./scripts/install-agent.sh https://your-server-ip:8443

# 3. Open dashboard
https://your-server-ip:8443/static/index.html   # or / if mounted
```

## Hardware-Specific Notes (Your Setup)

### HP Pavilion Gaming + Dell Latitude 5400 (your daily drivers)
- Both have good virtualization support
- Run agent in a lightweight VM or directly on host (root needed for cryptsetup/udev)
- For Coreboot experiments: the policy system can be extended to check `cbmem` or `coreboot` tables

### Nothing Phone 1 (rooted, pmOS/PostmarketOS)
- Agent can run in Termux or as native pmOS service
- Use `termux-usb` or direct /dev access for LUKS volumes if phone is used as workstation
- Tethering + Mullvad works great with the agent heartbeat

### Dodge SXT / Car Integration (future)
- Possible future policy: OBD-II + CAN bus monitoring via `can-utils` + `python-can`
- Not in v0.1.0 scope

## Production Hardening Checklist

- [ ] Replace self-signed cert with Let's Encrypt / proper CA
- [ ] Enable mTLS (client certs on agents)
- [ ] Move recovery keys to encrypted at-rest (AES-256-GCM + master key from HSM or TPM)
- [ ] Switch to PostgreSQL + connection pooling
- [ ] Add JWT/OAuth2 for dashboard + API
- [ ] Sign all policy payloads with ed25519
- [ ] Full audit logging to syslog + remote SIEM
- [ ] Rate limiting + fail2ban on server
- [ ] Automatic agent updates via your own repo + systemd timer

## Monitoring & Observability

- Prometheus + Grafana exporters can be added easily (expose /metrics)
- Agent can report compliance JSON on every heartbeat

## UAE / Dubai Practical Tips

- Use Etisalat uncapped data + Mullvad for agent <-> server
- Free workspaces: MBR Library has excellent power + WiFi for long coding sessions
- Parts sourcing (if adding hardware policies): Dragon Mart / Al Quoz / Sharjah for cables, SSDs, etc.

## Next Milestones (Roadmap)

- v0.2.0: Real mTLS + encrypted vault + Coreboot/BIOS attestation policy
- v0.3.0: Mobile agent for pmOS/Android + remote wipe
- v0.4.0: Full web UI in React/Next.js + multi-tenant

---

**You now have a complete, sovereign, forkable Linux MDM that respects your hardware and privacy goals.**
