"""Logging setup."""

import logging

from ploy.constants import LOG_FILE


def _build_logger() -> logging.Logger:
    logger = logging.getLogger("ploy")
    logger.setLevel(logging.DEBUG)
    handler = logging.FileHandler(LOG_FILE)
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s  %(levelname)-8s  %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )
    logger.addHandler(handler)
    return logger


log = _build_logger()
