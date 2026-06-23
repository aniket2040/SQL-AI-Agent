import pytest

from app.provider.database.postgres_repository import (
    PostgresRepository
)

from app.provider.llm.gemini_provider import (
    GeminiProvider
)



from app.services.schema_service import (
    SchemaService
)

from app.services.sql_generator_service import (
    SQLGeneratorService
)


@pytest.mark.asyncio
async def test_real_sql_generation():

    repository = PostgresRepository()

    schema_service = SchemaService(
        repository
    )

    llm_provider = GeminiProvider()

    generator = SQLGeneratorService(
        llm_provider=llm_provider,
        schema_service=schema_service
    )

    sql = await generator.generate_sql(
        "Show all customers"
    )

    print("\n")
    print("=" * 80)
    print("FINAL GENERATED SQL")
    print(sql)
    print("=" * 80)

    assert sql is not None