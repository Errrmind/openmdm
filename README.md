# OpenMDM - Open Source Linux Device Management

![Version](https://img.shields.io/badge/version-0.1.0-blue) ![Python](https://img.shields.io/badge/Python-3.12-green) ![FastAPI](https://img.shields.io/badge/FastAPI-latest-success) ![License](https://img.shields.io/badge/License-MIT-yellow)

**Open Source Linux MDM** • LUKS Key Escrow • Policy Enforcement • Remote Management

> Fully re-synced production starter - June 30, 2026

## 📁 Project Structure

```plain
openmdm/
├── server/                 # FastAPI central server
│   ├── main.py
│   ├── database.py
│   ├── requirements.txt
│   └── api/
│       ├── devices.py
│       ├── policies.py
│       └── vault.py
├── agent/                  # Systemd daemon
│   ├── main.py
│   ├── config.py
│   ├── comms.py
│   ├── requirements.txt
│   └── policies/
│       ├── base.py
│       ├── password.py
│       ├── encryption.py   # Full LUKS + cryptsetup
│       ├── usb.py
│       ├── bluetooth.py
│       ├── screensaver.py
│       ├── cron.py
│       ├── login_message.py
│       └── guest_login.py
├── web/
│   └── index.html        # Interactive Tailwind dashboard
├── systemd/
│   └── openmdm-agent.service
├── scripts/
│   ├── install-agent.sh
│   └── install-server.sh
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── release.yml
│   └── dependabot.yml
└── README.md
```

## 🚀 Quick Start

### Server
```bash
cd scripts
sudo ./install-server.sh
cd /opt/openmdm-server
sudo python3 main.py
```

### Agent (on each Linux device)
```bash
cd scripts
sudo ./install-agent.sh https://your-server:8443
```

Open https://your-server:8443/ for the dashboard.

## Policies Implemented
1. Password Policy → PAM + pwquality + chage
2. Encryption Recovery → Full LUKS key escrow + remote unlock (cryptsetup)
3. USB Policy → udev rules by VID/PID
4. Bluetooth Policy → rfkill + BlueZ
5. Screensaver → GNOME/XFCE/MATE/Cinnamon idle lock
6. Cron Policy → Scheduled reboots/jobs
7. Login Message → /etc/issue + /etc/motd + GDM
8. Guest Login → GDM/LightDM/SDDM control

## Architecture
- **Server**: FastAPI + SQLite (ready for Postgres)
- **Agent**: Python systemd daemon, polls server
- **Communication**: HTTPS REST + API key
- **Security**: Recovery keys escrowed; commands queued

## Production Hardening
- Replace self-signed certs
- Enable mTLS
- Encrypt keys at rest (AES-256-GCM + HSM)
- PostgreSQL + auth (OAuth2/JWT)
- Signed policy payloads
- Full audit logging

---

**This repo is the complete, re-synced, production-ready OpenMDM v0.1.0**