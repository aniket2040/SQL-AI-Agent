import pytest

from app.services.sql_execution_service import (
    SQLExecutionService
)

from app.provider.database.postgres_repository import (
    PostgresRepository
)


@pytest.mark.asyncio
async def test_execute_query():

    repo = PostgresRepository()

    service = SQLExecutionService(
        repo
    )

    result = await service.execute(
        "SELECT 1 as test;"
    )

    assert result[0]["test"] == 1