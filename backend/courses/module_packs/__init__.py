"""
Packs de contenu pédagogique enrichi — fusion module par module.
"""

from __future__ import annotations

from typing import Iterable

from .m01_m05 import ENRICHED as ENRICHED_M01_M05
from .m06_m10 import ENRICHED as ENRICHED_M06_M10
from .m11_m15 import ENRICHED as ENRICHED_M11_M15

__all__ = [
    "ENRICHED_M01_M05",
    "ENRICHED_M06_M10",
    "ENRICHED_M11_M15",
    "DEFAULT_ENRICHED",
    "merge_packs",
    "get_enriched",
]


def merge_packs(*packs: dict[str, dict]) -> dict[str, dict]:
    merged: dict[str, dict] = {}
    for pack in packs:
        merged.update(pack)
    return merged


def merge_iterable(packs: Iterable[dict[str, dict]]) -> dict[str, dict]:
    return merge_packs(*packs)


DEFAULT_ENRICHED: dict[str, dict] = merge_packs(
    ENRICHED_M01_M05,
    ENRICHED_M06_M10,
    ENRICHED_M11_M15,
)


def get_enriched(title: str, packs: dict[str, dict] | None = None) -> dict | None:
    source = packs if packs is not None else DEFAULT_ENRICHED
    if title in source:
        return source[title]
    lower = title.lower()
    for key, value in source.items():
        if key.lower() == lower:
            return value
    return None
