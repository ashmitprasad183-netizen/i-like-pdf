import logging
from typing import Callable, Optional


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("pdf_tool")
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    formatter = logging.Formatter("[%(levelname)s] %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


class StatusBus:
    def __init__(self) -> None:
        self._callback: Optional[Callable[[str], None]] = None

    def subscribe(self, callback: Callable[[str], None]) -> None:
        self._callback = callback

    def publish(self, message: str) -> None:
        if self._callback:
            self._callback(message)


