#!/usr/bin/env python3
"""
OpenMDM Server - Production FastAPI Application
Re-synced full production code - v0.1.0
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import APIKeyHeader
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import uvicorn
import logging
from pathlib import Path

# Local imports
try:
    from .database import init_db, get_db, Device, Policy, VaultKey
    from .api import devices as devices_api, policies as policies_api, vault as vault_api
except ImportError:
    # For direct run
    import sys
    sys.path.append(str(Path(__file__).parent))
    from database import init_db, get_db, Device, Policy, VaultKey
    from api import devices as devices_api, policies as policies_api, vault as vault_api

app = FastAPI(
    title="OpenMDM Server",
    version="0.1.0",
    description="Open Source Linux Device Management - Production Ready",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS for dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key Auth
API_KEY = "openmdm-prod-key-2026"  # Change in production!
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key"
        )
    return api_key

# Pydantic Models
class DeviceRegister(BaseModel):
    uuid: str = Field(..., description="Hardware UUID")
    hostname: str
    os_version: Optional[str] = None
    policies: List[str] = []

class Heartbeat(BaseModel):
    uuid: str
    status: str = "online"
    compliance: dict = {}

class PolicyAssign(BaseModel):
    device_uuid: str
    policy_name: str
    enabled: bool = True

class VaultEscrow(BaseModel):
    device_uuid: str
    volume: str
    recovery_key: str

class UnlockRequest(BaseModel):
    device_uuid: str
    volume: str

# Include routers
app.include_router(devices_api.router, prefix="/api/devices", tags=["devices"], dependencies=[Depends(verify_api_key)])
app.include_router(policies_api.router, prefix="/api/policies", tags=["policies"], dependencies=[Depends(verify_api_key)])
app.include_router(vault_api.router, prefix="/api/vault", tags=["vault"], dependencies=[Depends(verify_api_key)])

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "0.1.0", "service": "OpenMDM"}

@app.get("/")
async def root():
    return {
        "message": "OpenMDM Server Running",
        "docs": "/docs",
        "dashboard": "/static/index.html"
    }

# Mount static dashboard
static_path = Path(__file__).parent / "static"
if static_path.exists():
    app.mount("/static", StaticFiles(directory=str(static_path), html=True), name="static")
else:
    # Fallback to web/
    web_path = Path(__file__).parent.parent / "web"
    if web_path.exists():
        app.mount("/", StaticFiles(directory=str(web_path), html=True), name="web")

if __name__ == "__main__":
    init_db()
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8443,
        ssl_keyfile="certs/server.key",
        ssl_certfile="certs/server.crt"
    )
