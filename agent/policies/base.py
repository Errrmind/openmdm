#!/usr/bin/env python3
"""Base Policy Class"""
from abc import ABC, abstractmethod

class PolicyBase(ABC):
    name = "base"
    
    @abstractmethod
    def apply(self, config: dict = None):
        pass
    
    @abstractmethod
    def check_compliance(self):
        pass
