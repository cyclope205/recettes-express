"""Le prompt vocal demande la cle 'categorie' : _normalize_detected_items doit
l'accepter (en plus de 'category') au lieu de l'ignorer et retomber sur
l'heuristique par mot-cle."""

from custom_components.recettes_express.gemini_client import (
    RECOGNITION_PROMPT_TEMPLATE,
    _normalize_detected_items,
)


def test_voice_prompt_key_categorie_is_used():
    # "Yaourt" -> heuristique != surgeles ; la categorie fournie par l'IA gagne.
    items = _normalize_detected_items(
        [{"name": "Truc", "unit": "piece", "categorie": "surgeles"}]
    )
    assert items[0]["category"] == "surgeles"


def test_category_key_still_takes_precedence():
    items = _normalize_detected_items(
        [{"name": "Truc", "unit": "piece", "category": "boissons", "categorie": "surgeles"}]
    )
    assert items[0]["category"] == "boissons"


def test_invalid_categorie_falls_back_to_guess():
    items = _normalize_detected_items(
        [{"name": "Tomate", "unit": "piece", "categorie": "pas-une-categorie"}]
    )
    assert items[0]["category"] == "fruits_legumes"


def test_photo_prompt_lists_all_categories():
    from custom_components.recettes_express.const import CATEGORIES

    for category in CATEGORIES:
        assert category in RECOGNITION_PROMPT_TEMPLATE
