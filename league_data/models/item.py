from dataclasses import dataclass


@dataclass
class Item:
    # item
    item_key: int | None = None             # the dict key, e.g. "1001"
    item_name: str | None = None
    item_description: str | None = None     # HTML-ish markup
    item_plaintext: str | None = None
    item_colloq: str | None = None          # search aliases
    item_depth: int | None = None           # tier in the build tree
    item_in_store: bool | None = None
    item_required_champion: str | None = None

    # image
    item_image_full: str | None = None
    item_image_sprite: str | None = None
    item_image_group: str | None = None
    item_image_x: int | None = None
    item_image_y: int | None = None
    item_image_w: int | None = None
    item_image_h: int | None = None

    # gold
    item_gold_base: int | None = None
    item_gold_total: int | None = None
    item_gold_sell: int | None = None
    item_gold_purchasable: bool | None = None

    # lists / sparse objects, stored as strings in raw
    item_tags: str | None = None            # ",".join(tags)
    item_from: str | None = None            # ",".join(from) -> components
    item_into: str | None = None            # ",".join(into) -> upgrades
    item_maps: str | None = None            # json.dumps(maps)
    item_stats: str | None = None           # json.dumps(stats)

    # load metadata
    version: str | None = None
    source_url: str | None = None
