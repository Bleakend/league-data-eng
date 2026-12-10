import requests
import logging
from league_data import logging_config
from league_data.entities.Champions import Champion
from league_data.entities.Champions_stats import ChampionStats
logger = logging.getLogger(__name__)
logging_config.setup_logging("static_entities", logging.INFO)


def load_champions(version: str, champions_endpoint: str) -> dict:
    champions_endpoint = champions_endpoint.replace("<version>", version)
    champion_list: list[Champion] = []
    champion_stats_list: list[ChampionStats] = []

    champions_request = requests.get(champions_endpoint)
    if (champions_request.status_code != 200):
        logger.error(f"GET: Champions Endpoint failed, status code: {champions_request.status_code}")
        return None
    logger.info(f"GET: Champions Endpoint passed, status code: {champions_request.status_code}")

    champions_data = champions_request.json().get('data')
    if (not champions_data):
        logger.error("GET: Champions, field 'data' was not found")
        return None
    for champion_name, champion in champions_data.items():
        champion_id = int(champion["key"])
        info = champion["info"]
        stats = champion["stats"]

        champion_list.append(Champion(
            champion_id=champion_id,
            ddragon_id=champion["id"],
            version=version,
            name=champion["name"],
            title=champion["title"],
            blurb=champion["blurb"],
            partype=champion["partype"],
            tags=champion["tags"],
            attack=info["attack"],
            defense=info["defense"],
            magic=info["magic"],
            difficulty=info["difficulty"],
        ))

        champion_stats_list.append(ChampionStats(
            champion_id=champion_id,
            version=version,
            hp=stats["hp"],
            hp_per_level=stats["hpperlevel"],
            mp=stats["mp"],
            mp_per_level=stats["mpperlevel"],
            move_speed=stats["movespeed"],
            armor=stats["armor"],
            armor_per_level=stats["armorperlevel"],
            spell_block=stats["spellblock"],
            spell_block_per_level=stats["spellblockperlevel"],
            attack_range=stats["attackrange"],
            hp_regen=stats["hpregen"],
            hp_regen_per_level=stats["hpregenperlevel"],
            mp_regen=stats["mpregen"],
            mp_regen_per_level=stats["mpregenperlevel"],
            crit=stats["crit"],
            crit_per_level=stats["critperlevel"],
            attack_damage=stats["attackdamage"],
            attack_damage_per_level=stats["attackdamageperlevel"],
            attack_speed=stats["attackspeed"],
            attack_speed_per_level=stats["attackspeedperlevel"],
        ))
    logger.info("GET: Champions Data Extracted.")
