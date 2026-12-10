from dataclasses import dataclass


@dataclass
class Champion:
    champion_id: int
    ddragon_id: str
    version: str
    name: str
    title: str
    blurb: str
    partype: str
    tags: list[str]
    attack: int
    defense: int
    magic: int
    difficulty: int
