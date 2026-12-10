import requests
import json
import logging
from league_data import logging_config

STATIC_CDN_PATH = r"league_data\static_entities\static-cdn.json"
logger = logging.getLogger(__name__)


def read_endpoints():
    try:
        with open(STATIC_CDN_PATH, "r", encoding="utf-8") as file:
            endpoints = json.load(file)

        for key, value in endpoints.items():
            if (value):
                logger.info(f"{key}: {value} fetched correctly")
            else:
                logger.error(f"{key}: {value} is empty")
    except Exception as e:
        logger.exception(f"Failed to fetch static endpoints, {e}")
        endpoints = None
    return endpoints


def get_version(version_endpoint) -> int:
    version_request = requests.get(version_endpoint)

    if (version_request.status_code != 200):
        logger.error(f"GET: version failed, status code: {version_request.status_code}")
        return None
    version = version_request.json()[0]
    logger.info(f"GET:version passed, status code: {version_request.status_code}, version: {version}")
    return version


if __name__ == "__main__":
    logging_config.setup_logging("main", logging.INFO)
    endpoints_list = read_endpoints()
    if (endpoints_list is None):
        logger.error("Could not read static endpoints list")
        exit(-1)
    version = get_version(endpoints_list.get('version_endpoint'))

    exit(0)
