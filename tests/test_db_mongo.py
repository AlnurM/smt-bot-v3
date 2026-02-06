"""
Integration test for MongoDB: insert and read. Skips if MONGODB_URI is not set.
"""
import os

import pytest

# Only run if MONGODB_URI is set (e.g. local or CI with test MongoDB)
pytestmark = pytest.mark.skipif(
    not os.environ.get("MONGODB_URI"),
    reason="MONGODB_URI not set",
)


def test_mongo_insert_read() -> None:
    from backend.db.mongo import test_insert_read
    assert test_insert_read() is True
