import logging
import sys

from league_data.core import logging_config
from league_data.core.settings import load_env
from league_data.db.connection import get_connection, close_connection
from league_data.db.repositories.champions import insert_raw_champions
from league_data.db.repositories.items import insert_raw_items
from league_data.extract.ddragon import read_endpoints, get_version, get_champions, get_items

logger = logging.getLogger(__name__)


def run() -> int:
    endpoints = read_endpoints()
    if endpoints is None:
        logger.error("Could not read static endpoints list")
        return 1

    version = get_version(endpoints.get("version_endpoint"))
    if version is None:
        return 1

    champions = get_champions(version, endpoints.get("champions_endpoint"))
    if not champions:
        return 1

    items = get_items(version, endpoints.get("items_endpoint"))
    if not items:
        return 1

    connection = get_connection()
    try:
        inserted = insert_raw_champions(connection, champions, version)
        logger.info(f"DB: inserted {inserted} champions into raw_champion")
        inserted = insert_raw_items(connection, items, version)
        logger.info(f"DB: inserted {inserted} items into raw_item")
    finally:
        close_connection(connection)
    return 0


if __name__ == "__main__":
    logging_config.setup_logging("static_entities", logging.INFO)
    load_env()
    sys.exit(run())
