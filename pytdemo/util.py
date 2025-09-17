import json
import logging
from typing import Any, Dict


def partly_pretty_format(data: Dict[str, Any]) -> str:
    """TODO: Implement this function"""
    return json.dumps(data, indent=4, sort_keys=True)


def setup_logging():
    """Set up console logger for normal operation."""
    logger = logging.getLogger("pytest_practice")
    logger.setLevel(logging.DEBUG)

    # Console logging
    log_formatter = logging.Formatter("[%(levelname)-8s] [%(name)-24s] %(message)s")
    log_handler = logging.StreamHandler()
    log_handler.setFormatter(log_formatter)
    log_handler.setLevel(logging.DEBUG)

    logger.addHandler(log_handler)
