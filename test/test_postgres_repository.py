import pytest
from app.provider.database.postgres_repository import (
PostgresRepository
)


@pytest.mark.asyncio
async def test_schema_repository():

    repo = PostgresRepository()

    schema = await repo.get_schema()

    assert isinstance(schema, str)
    assert len(schema) > 0

