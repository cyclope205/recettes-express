"""La validation d'une consommation doit tolerer l'erreur d'arrondi flottant
(comme la suppression d'un item epuise, 1e-9) : 0.3 - 0.1 = 0.19999999999999998
doit encore permettre de consommer 0.2."""

import asyncio
from unittest.mock import AsyncMock, MagicMock

from custom_components.recettes_express.storage import StockManager


def _manager():
    manager = StockManager(MagicMock())
    manager._async_save = AsyncMock()
    return manager


def test_consume_remaining_after_float_rounding():
    async def main():
        m = _manager()
        item_id = await m.async_add_item("Farine", 0.3, "kg", "2030-01-01")
        assert (
            await m.async_consume_items([{"item_id": item_id, "quantity": 0.1, "unit": "kg"}]) == 1
        )
        assert (
            await m.async_consume_items([{"item_id": item_id, "quantity": 0.2, "unit": "kg"}]) == 1
        )
        assert item_id not in m._items

    asyncio.run(main())


def test_consume_more_than_available_still_refused():
    async def main():
        m = _manager()
        item_id = await m.async_add_item("Farine", 0.3, "kg", "2030-01-01")
        assert (
            await m.async_consume_items([{"item_id": item_id, "quantity": 0.31, "unit": "kg"}]) == 0
        )
        assert m._items[item_id]["quantity"] == 0.3

    asyncio.run(main())
