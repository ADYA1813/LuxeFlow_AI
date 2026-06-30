"""
LuxeFlow AI
Main Entry Point
"""

from app.logger.logger import logger
from app.ui.main_window import run


def main():
    logger.info("Application Started")
    run()
    logger.info("Application Closed")


if __name__ == "__main__":
    main()