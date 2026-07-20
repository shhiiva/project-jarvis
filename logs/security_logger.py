import logging
import os
from datetime import datetime


LOG_DIR = "logs"

if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)


logging.basicConfig(
    filename=f"{LOG_DIR}/security_events.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_event(event_type, message):
    logging.info(
        f"{event_type}: {message}"
    )


def logs_security_event(event_type, message):
    log_event(event_type, message)