from dataclasses import dataclass


@dataclass
class ChampionStats:
    champion_id: int
    version: str
    hp: float
    hp_per_level: float
    mp: float
    mp_per_level: float
    move_speed: float
    armor: float
    armor_per_level: float
    spell_block: float
    spell_block_per_level: float
    attack_range: float
    hp_regen: float
    hp_regen_per_level: float
    mp_regen: float
    mp_regen_per_level: float
    crit: float
    crit_per_level: float
    attack_damage: float
    attack_damage_per_level: float
    attack_speed: float
    attack_speed_per_level: float
