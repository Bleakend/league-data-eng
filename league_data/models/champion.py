from dataclasses import dataclass


@dataclass
class Champion:
    # champion
    champion_key: int | None = None
    champion_id: str | None = None
    name: str | None = None
    title: str | None = None
    blurb: str | None = None
    partype: str | None = None
    tags: str | None = None

    # info
    info_attack: int | None = None
    info_defense: int | None = None
    info_magic: int | None = None
    info_difficulty: int | None = None

    # image
    image_full: str | None = None
    image_sprite: str | None = None
    image_group: str | None = None
    image_x: int | None = None
    image_y: int | None = None
    image_w: int | None = None
    image_h: int | None = None

    # stats
    hp: float | None = None
    hpperlevel: float | None = None
    mp: float | None = None
    mpperlevel: float | None = None
    movespeed: float | None = None
    armor: float | None = None
    armorperlevel: float | None = None
    spellblock: float | None = None
    spellblockperlevel: float | None = None
    attackrange: float | None = None
    hpregen: float | None = None
    hpregenperlevel: float | None = None
    mpregen: float | None = None
    mpregenperlevel: float | None = None
    crit: float | None = None
    critperlevel: float | None = None
    attackdamage: float | None = None
    attackdamageperlevel: float | None = None
    attackspeedperlevel: float | None = None
    attackspeed: float | None = None

    # load metadata (loaded_at is set by the DB default)
    version: str | None = None
    source_url: str | None = None
