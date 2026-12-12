import json
import logging
import requests

from league_data.core.settings import CONFIG_PATH
from league_data.models.champion import Champion
from league_data.models.item import Item

STATIC_CDN_PATH = CONFIG_PATH / "static_cdn.json"
logger = logging.getLogger(__name__)


def read_endpoints() -> dict | None:
    try:
        with open(STATIC_CDN_PATH, "r", encoding="utf-8") as file:
            endpoints = json.load(file)

        for key, value in endpoints.items():
            if value:
                logger.info(f"{key}: {value} fetched correctly")
            else:
                logger.error(f"{key}: {value} is empty")
    except Exception as e:
        logger.exception(f"Failed to fetch static endpoints, {e}")
        endpoints = None
    return endpoints


def get_version(version_endpoint: str) -> str | None:
    version_request = requests.get(version_endpoint, timeout=30)

    if version_request.status_code != 200:
        logger.error(f"GET: version failed, status code: {version_request.status_code}")
        return None
    version = version_request.json()[0]
    logger.info(f"GET:version passed, status code: {version_request.status_code}, version: {version}")
    return version


def get_champions(version: str, champions_endpoint: str) -> list[Champion] | None:
    url = champions_endpoint.replace("<version>", version)
    champion_list: list[Champion] = []

    response = requests.get(url, timeout=30)
    if response.status_code != 200:
        logger.error(f"GET: Champions Endpoint failed, status code: {response.status_code}")
        return None
    logger.info(f"GET: Champions Endpoint passed, status code: {response.status_code}")

    champions_data = response.json().get("data")
    if not champions_data:
        logger.error("GET: Champions, field 'data' was not found")
        return None

    for champion in champions_data.values():
        info = champion.get("info", {})
        image = champion.get("image", {})
        stats = champion.get("stats", {})

        champion_list.append(Champion(
            champion_key=int(champion["key"]),
            champion_id=champion.get("id"),
            name=champion.get("name"),
            title=champion.get("title"),
            blurb=champion.get("blurb"),
            partype=champion.get("partype"),
            tags=",".join(champion.get("tags", [])),

            info_attack=info.get("attack"),
            info_defense=info.get("defense"),
            info_magic=info.get("magic"),
            info_difficulty=info.get("difficulty"),

            image_full=image.get("full"),
            image_sprite=image.get("sprite"),
            image_group=image.get("group"),
            image_x=image.get("x"),
            image_y=image.get("y"),
            image_w=image.get("w"),
            image_h=image.get("h"),

            hp=stats.get("hp"),
            hpperlevel=stats.get("hpperlevel"),
            mp=stats.get("mp"),
            mpperlevel=stats.get("mpperlevel"),
            movespeed=stats.get("movespeed"),
            armor=stats.get("armor"),
            armorperlevel=stats.get("armorperlevel"),
            spellblock=stats.get("spellblock"),
            spellblockperlevel=stats.get("spellblockperlevel"),
            attackrange=stats.get("attackrange"),
            hpregen=stats.get("hpregen"),
            hpregenperlevel=stats.get("hpregenperlevel"),
            mpregen=stats.get("mpregen"),
            mpregenperlevel=stats.get("mpregenperlevel"),
            crit=stats.get("crit"),
            critperlevel=stats.get("critperlevel"),
            attackdamage=stats.get("attackdamage"),
            attackdamageperlevel=stats.get("attackdamageperlevel"),
            attackspeedperlevel=stats.get("attackspeedperlevel"),
            attackspeed=stats.get("attackspeed"),

            version=version,
            source_url=url,
        ))

    logger.info(f"GET: Champions Data Extracted, {len(champion_list)} champions.")
    return champion_list


def get_items(version: str, items_endpoint: str) -> list[Item] | None:
    url = items_endpoint.replace("<version>", version)
    items_list: list[Champion] = []

    response = requests.get(url, timeout=30)
    if response.status_code != 200:
        logger.error(f"GET: Items Endpoint failed, status code: {response.status_code}")
        return None
    logger.info(f"GET: Items Endpoint passed, status code: {response.status_code}")

    items_data = response.json().get("data")
    if not items_data:
        logger.error("GET: Items, field 'data' was not found")
        return None
    for item_key, item in items_data.items():
        image = item.get("image", {})
        gold = item.get("gold", {})

        items_list.append(Item(
            item_key=int(item_key),
            item_name=item.get("name"),
            item_description=item.get("description"),
            item_plaintext=item.get("plaintext"),
            item_colloq=item.get("colloq"),
            item_depth=item.get("depth"),
            item_in_store=item.get("inStore"),
            item_required_champion=item.get("requiredChampion"),

            item_image_full=image.get("full"),
            item_image_sprite=image.get("sprite"),
            item_image_group=image.get("group"),
            item_image_x=image.get("x"),
            item_image_y=image.get("y"),
            item_image_w=image.get("w"),
            item_image_h=image.get("h"),

            item_gold_base=gold.get("base"),
            item_gold_total=gold.get("total"),
            item_gold_sell=gold.get("sell"),
            item_gold_purchasable=gold.get("purchasable"),

            item_tags=",".join(item.get("tags", [])),
            item_from=",".join(item.get("from", [])),
            item_into=",".join(item.get("into", [])),
            item_maps=json.dumps(item.get("maps", {})),
            item_stats=json.dumps(item.get("stats", {})),

            version=version,
            source_url=url,
        ))
    logger.info(f"GET: Items Data Extracted, {len(items_list)} champions.")
    return items_list
