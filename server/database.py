#!/usr/bin/env python3
"""OpenMDM SQLite Database Layer - Production"""

from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, JSON, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./openmdm.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Device(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, unique=True, index=True)
    hostname = Column(String)
    os_version = Column(String, nullable=True)
    last_seen = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="online")
    compliance = Column(JSON, default={})
    registered_at = Column(DateTime, default=datetime.utcnow)

class Policy(Base):
    __tablename__ = "policies"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    description = Column(Text)
    enabled = Column(Boolean, default=True)
    config = Column(JSON, default={})
    created_at = Column(DateTime, default=datetime.utcnow)

class VaultKey(Base):
    __tablename__ = "vault_keys"
    id = Column(Integer, primary_key=True, index=True)
    device_uuid = Column(String, index=True)
    volume = Column(String)
    recovery_key = Column(Text)  # TODO: encrypt at rest in prod
    created_at = Column(DateTime, default=datetime.utcnow)
    used = Column(Boolean, default=False)
