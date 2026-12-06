"""La validation de la cle Gemini ne doit jamais mettre la cle dans l'URL."""

from __future__ import annotations

import asyncio
from unittest.mock import MagicMock, patch

from custom_components.recettes_express import config_flow


class _Resp:
    status = 200

    async def text(self):
        return ""


class _Ctx:
    async def __aenter__(self):
        return _Resp()

    async def __aexit__(self, *exc):
        return False


def test_validate_api_key_sends_key_in_header_not_url():
    session = MagicMock()
    session.post = MagicMock(return_value=_Ctx())
    with patch.object(config_flow, "async_get_clientsession", return_value=session):
        ok, err = asyncio.run(config_flow._async_validate_api_key(MagicMock(), "SECRET123"))
    assert (ok, err) == (True, None)
    args, kwargs = session.post.call_args
    assert "SECRET123" not in args[0]
    assert "key=" not in args[0]
    assert kwargs["headers"] == {"x-goog-api-key": "SECRET123"}
