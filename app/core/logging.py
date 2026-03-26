# app/core/logging.py

import logging

LOG_FORMAT = "%(asctime)s - [%(levelname)s] - %(name)s - %(message)s"
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

logger = logging.getLogger("bank-api-logger")


def log_info(message: str):
    logger.info(message)


def log_error(message: str):
    logger.error(message)