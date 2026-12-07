"""Le capteur 'Bientot perime' depend de la date du jour : il doit aussi se
rafraichir periodiquement, pas seulement sur SIGNAL_STOCK_UPDATED, sinon il
reste fige d'un jour a l'autre tant que le stock ne change pas."""

import asyncio
from unittest.mock import MagicMock, patch

from custom_components.recettes_express import sensor as S


def _sensor():
    sensor = S.ExpiringSoonSensor(MagicMock(entry_id="e1"), MagicMock())
    sensor.hass = MagicMock()
    sensor.async_write_ha_state = MagicMock()
    return sensor


def test_expiring_sensor_registers_periodic_refresh_and_writes_state():
    sensor = _sensor()
    with (
        patch.object(S, "async_dispatcher_connect", return_value=MagicMock()),
        patch.object(S, "async_track_time_change", return_value=MagicMock(), create=True) as track,
    ):
        asyncio.run(sensor.async_added_to_hass())
    assert track.call_count == 1
    callback = track.call_args.args[1]
    callback(None)
    sensor.async_write_ha_state.assert_called_once()


def test_expiring_sensor_still_listens_to_stock_signal():
    sensor = _sensor()
    with (
        patch.object(S, "async_dispatcher_connect", return_value=MagicMock()) as connect,
        patch.object(S, "async_track_time_change", return_value=MagicMock(), create=True),
    ):
        asyncio.run(sensor.async_added_to_hass())
    assert connect.call_count == 1


def test_count_sensor_does_not_get_a_timer():
    sensor = S.StockCountSensor(MagicMock(entry_id="e1"), MagicMock())
    sensor.hass = MagicMock()
    with (
        patch.object(S, "async_dispatcher_connect", return_value=MagicMock()),
        patch.object(S, "async_track_time_change", return_value=MagicMock(), create=True) as track,
    ):
        asyncio.run(sensor.async_added_to_hass())
    assert track.call_count == 0
