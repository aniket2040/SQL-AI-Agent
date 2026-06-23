import pytest

from app.services.schema_service import SchemaService
from app.provider.database.postgres_repository import (
    PostgresRepository
)


@pytest.mark.asyncio
async def test_schema_service():

    repo = PostgresRepository()

    service = SchemaService(repo)

    schema = await service.get_schema_context()

    assert isinstance(schema, str)
    assert len(schema) > 0