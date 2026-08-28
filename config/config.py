"""
LuxeFlow AI
Configuration Manager
"""

from app.config.settings import Settings as _Settings


class Config(_Settings):
    """Compatibility wrapper used by legacy desktop modules."""

    DEBUG = _Settings.DEBUG
