"""
LuxeFlow AI
Central Application Logger
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


# Project root:
# app/logger/logger.py -> app -> project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# All LuxeFlow application logs live here.
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "luxeflow.log"

LOG_FORMAT = "%(asctime)s | %(levelname)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S,%(msecs)03d"


def _create_logger():
    """Create and configure the single shared LuxeFlow logger."""

    app_logger = logging.getLogger("LuxeFlow")

    app_logger.setLevel(logging.INFO)
    app_logger.propagate = False

    # Prevent duplicate entries if this module is imported more than once.
    if app_logger.handlers:
        return app_logger

    formatter = logging.Formatter(
        LOG_FORMAT,
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # ------------------------------------------------------------
    # File handler
    # ------------------------------------------------------------

    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )

    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    # ------------------------------------------------------------
    # Console handler
    # ------------------------------------------------------------

    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # ------------------------------------------------------------
    # Register handlers
    # ------------------------------------------------------------

    app_logger.addHandler(file_handler)
    app_logger.addHandler(console_handler)

    return app_logger


logger = _create_logger()


def log_exception(message, exc):
    """
    Log an exception with its traceback.

    Example:
        try:
            ...
        except Exception as exc:
            log_exception("Upload failed", exc)
    """

    logger.error(
        "%s: %s",
        message,
        exc,
        exc_info=True,
    )