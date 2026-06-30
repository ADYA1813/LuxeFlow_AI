"""
LuxeFlow AI
Configuration Manager
"""

from pathlib import Path


class Config:
    """Application configuration."""

    # Project information
    APP_NAME = "LuxeFlow AI"
    VERSION = "0.1.0"

    # Root directory
    ROOT_DIR = Path(__file__).resolve().parent.parent

    # Project folders
    APP_DIR = ROOT_DIR / "app"
    ASSETS_DIR = ROOT_DIR / "assets"
    CACHE_DIR = ROOT_DIR / "cache"
    CONFIG_DIR = ROOT_DIR / "config"
    LOGS_DIR = ROOT_DIR / "logs"
    REELS_DIR = ROOT_DIR / "reels"
    TEMP_DIR = ROOT_DIR / "temp"

    DEBUG = True