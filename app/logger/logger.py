"""
LuxeFlow AI
Logging System
"""

import logging
from pathlib import Path

from config.config import Config


LOG_FILE = Path(Config.LOGS_DIR) / "luxe_flow.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("LuxeFlowAI")