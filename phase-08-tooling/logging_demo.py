"""Logging basics: basicConfig, levels, and logging to a file."""
import logging
from pathlib import Path

LOG_FILE = Path(__file__).with_name("app.log")

logging.basicConfig(
    level=logging.DEBUG,  # show this level and everything above it
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),  # also print to the terminal
    ],
)
logger = logging.getLogger(__name__)


def divide(a, b):
    logger.debug("divide called with a=%s b=%s", a, b)
    try:
        return a / b
    except ZeroDivisionError:
        logger.exception("Division failed")  # ERROR level plus traceback
        return None


def main():
    logger.debug("Detailed info for debugging")
    logger.info("Normal event: program started")
    logger.warning("Something unexpected, but still running")
    logger.error("An operation failed")
    logger.critical("The program may not be able to continue")
    divide(10, 2)
    divide(1, 0)


if __name__ == "__main__":
    main()