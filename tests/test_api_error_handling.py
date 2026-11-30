import json
from unittest.mock import MagicMock

import pytest

from backend.main import unhandled_exception_handler


@pytest.mark.asyncio
async def test_unhandled_api_errors_do_not_expose_exception_details():
    response = await unhandled_exception_handler(
        MagicMock(),
        RuntimeError("private database path: /home/user/private.db"),
    )

    assert response.status_code == 500
    assert json.loads(response.body) == {"detail": "Internal server error"}
