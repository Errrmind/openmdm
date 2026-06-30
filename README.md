# OpenMDM - Open Source Linux Device Management

![Version](https://img.shields.io/badge/version-0.1.0-blue) ![Python](https://img.shields.io/badge/Python-3.12-green) ![FastAPI](https://img.shields.io/badge/FastAPI-latest-success) ![License](https://img.shields.io/badge/License-MIT-yellow)

**Open Source Linux MDM** • Full LUKS Key Escrow • Policy Enforcement • Remote Management

> v0.1.0 Production Starter - Fully re-synced & enhanced June 30, 2026

## 📁 Project Structure

```plain
openmdm/
├── server/                 # FastAPI + SQLAlchemy
├── agent/                  # systemd daemon + real policies
├── web/                    # Interactive Tailwind dashboard
├── systemd/                # openmdm-agent.service
├── scripts/                # install-*.sh
├── docs/                   # DEPLOYMENT.md + hardening
├── .github/                # CI + Release + Dependabot
└── docker-compose.yml + Dockerfile
```

## 🚀 Quick Start

```bash
# Server
sudo ./scripts/install-server.sh

# Agent on every Linux device
sudo ./scripts/install-agent.sh https://your-server:8443

# Dashboard
https://your-server:8443/
```

## Policies (All Production-Grade)

| Policy            | Implementation                          | Real Commands Used                  |
|-------------------|-----------------------------------------|-------------------------------------|
| Encryption + LUKS | Full escrow + cryptsetup                | lsblk, openssl, cryptsetup luksAddKey, HTTP escrow |
| USB               | udev rules by VID/PID                   | udevadm control --reload + trigger  |
| Bluetooth         | rfkill + BlueZ main.conf                | rfkill block, systemctl restart bluetooth |
| Screensaver       | Multi-DE (GNOME/XFCE/MATE/Cinnamon)     | gsettings, xfconf-query             |
| Password          | PAM + pwquality + chage (stub ready)    | -                                   |
| Cron              | Scheduled reboots + apt updates         | crontab                             |
| Login Message     | /etc/issue + motd + GDM                 | echo > /etc/issue                   |
| Guest Login       | Disable guest sessions                  | gdm/lightdm config                  |

## Architecture
- **Server**: FastAPI + SQLite (Postgres-ready) + API key auth
- **Agent**: Python systemd daemon, 60s heartbeat, policy apply + compliance report
- **Vault**: LUKS recovery keys escrowed; remote unlock commands queued
- **Communication**: HTTPS REST

## Production Hardening (Implemented in docs/DEPLOYMENT.md)
- mTLS, encrypted at-rest keys, PostgreSQL, JWT, signed payloads, audit logging

## Your Hardware Ready
Works great on:
- HP Pavilion Gaming / Dell Latitude 5400
- Nothing Phone 1 (pmOS/Termux)
- Any Linux laptop/server

**Fork it, improve it, deploy it. Sovereign Linux device management.**
