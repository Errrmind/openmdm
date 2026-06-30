#!/usr/bin/env python3
"""Policies API - Production"""
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class PolicyCreate(BaseModel):
    name: str
    config: dict = {}

@router.get("/")
async def list_policies():
    return [
        {"id": 1, "name": "encryption", "enabled": True},
        {"id": 2, "name": "password", "enabled": True},
        {"id": 3, "name": "usb_block", "enabled": False}
    ]

@router.post("/assign")
async def assign_policy(policy: dict):
    return {"status": "assigned", "policy": policy}
