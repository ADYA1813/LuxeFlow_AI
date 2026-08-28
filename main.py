"""
LuxeFlow AI
Main Entry Point — luxury web atelier
"""

from app.logger.logger import logger
from app.web.server import run


def main() -> None:
    logger.info("LuxeFlow AI web atelier starting")
    run()


if __name__ == "__main__":
    main()
