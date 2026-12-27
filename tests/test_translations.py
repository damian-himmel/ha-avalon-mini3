"""Every translation must cover the same texts and placeholders as the English one."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any

import pytest

import custom_components.avalon_mini3 as integration

TRANSLATIONS = Path(integration.__file__).parent / "translations"
LANGUAGES = sorted(path.stem for path in TRANSLATIONS.glob("*.json") if path.stem != "en")


def load_placeholders(language: str) -> dict[str, list[str]]:
    """Map the path of every text to the placeholders it contains."""

    def walk(node: dict[str, Any], prefix: str = "") -> dict[str, list[str]]:
        result: dict[str, list[str]] = {}
        for key, value in node.items():
            path = f"{prefix}{key}"
            if isinstance(value, dict):
                result |= walk(value, f"{path}.")
            else:
                assert value.strip(), f"{language}: {path} is empty"
                result[path] = sorted(re.findall(r"{\w+}", value))
        return result

    return walk(json.loads((TRANSLATIONS / f"{language}.json").read_text(encoding="utf-8")))


@pytest.mark.parametrize("language", LANGUAGES)
def test_translation_matches_english(language: str) -> None:
    assert load_placeholders(language) == load_placeholders("en")
