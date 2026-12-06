import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


# Project Paths

PROJECT_ROOT = Path(__file__).resolve().parent.parent

LOG_DIR = PROJECT_ROOT / "logs"

LOG_FILE = LOG_DIR / "finsight.log"


# Logger Configuration

def get_logger():

    logger = logging.getLogger("FinSight")

    logger.setLevel(logging.INFO)

    logger.propagate = False

    # Avoid duplicate handlers during Streamlit reruns

    if not any(
        isinstance(handler, RotatingFileHandler)
        for handler in logger.handlers
    ):

        LOG_DIR.mkdir(parents=True, exist_ok=True)

        handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=1_000_000,
            backupCount=3,
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger