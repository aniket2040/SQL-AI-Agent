import pytest

from app.domain.contracts import LLMProvider
from app.services.schema_service import SchemaService
from app.services.sql_generator_service import SQLGeneratorService
from app.provider.database.postgres_repository import PostgresRepository


class FakeLLMProvider(LLMProvider):

    async def generate(
        self,
        prompt: str
    ) -> str:

        return """
SELECT *
FROM customers;
"""


@pytest.mark.asyncio
async def test_sql_generator():

    repo = PostgresRepository()

    schema_service = SchemaService(
        repo
    )

    provider = FakeLLMProvider()

    service = SQLGeneratorService(
        provider,
        schema_service
    )

    sql = await service.generate_sql(
        "Show all customers"
    )

    assert "SELECT" in sql.upper()