import logging
import sys
from typing import Any
import hashlib

import structlog


def configure_logging(log_level: str = "INFO") -> None:
    timestamper = structlog.processors.TimeStamper(fmt="iso")

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            timestamper,
            structlog.stdlib.add_log_level,
            structlog.processors.format_exc_info,
            structlog.processors.dict_tracebacks,
            filter_pii,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.getLevelName(log_level)),
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(message)s"))

    logging.basicConfig(level=log_level, handlers=[handler], force=True)


def filter_pii(_, __, event_dict: dict[str, Any]) -> dict[str, Any]:
    if "texto" in event_dict:
        texto = event_dict["texto"]
        event_dict["texto_hash"] = hashlib.sha256(texto.encode("utf-8")).hexdigest()
        event_dict.pop("texto")
    return event_dict

