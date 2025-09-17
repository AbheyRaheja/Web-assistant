import logging
import os
from logging import StreamHandler, Formatter

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

def configure_logging():
    handler = StreamHandler()
    handler.setFormatter(Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s"))
    root = logging.getLogger()
    root.setLevel(LOG_LEVEL)
    # avoid duplicate handlers
    if not any(isinstance(h, StreamHandler) for h in root.handlers):
        root.addHandler(handler)
    return root

logger = configure_logging()
