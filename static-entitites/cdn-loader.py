import requests
from enum import Enum, auto
import logging
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import logging_config  # noqa: E402
logger = logging.getLogger(__name__)
logging_config.setup_logging("main", logging.INFO)


class CDN_TYPE(Enum):
    CHAMPIONS = auto()
    ITEMS = auto()


def load_cdn(version_number: int, endpoint: str, cdn_type: CDN_TYPE):
    cdn_request = requests.get(endpoint.replace('<version>', version_number))

    if (cdn_request.status_code != 200):
        logger.error(f"GET: {cdn_type.name} failed, status code: {cdn_request.status_code}")
        return None
    logger.info(f"GET:{cdn_type.name} passed, status code: {cdn_request.status_code}")

    return cdn_request.json().get('data')
