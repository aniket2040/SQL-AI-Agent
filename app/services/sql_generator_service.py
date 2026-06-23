from app.domain.contracts import (
LLMProvider
)

from app.services.schema_service import (
SchemaService
)
from app.services.sql_cleaner import (
    SQLCleaner
)
from app.services.prompt_builder import (
    PromptBuilder
)

class SQLGeneratorService:

    def __init__(
        self,
        llm_provider: LLMProvider,
        schema_service: SchemaService
    ):
        self._llm_provider = llm_provider
        self._schema_service = schema_service

    async def generate_sql(
        self,
        question: str
    ) -> str:

        schema = (
            await self._schema_service
            .get_schema_context()
        )

        prompt = (
            PromptBuilder
            .build_sql_generation_prompt(
                question=question,
                schema=schema
            )
        )

        sql = await self._llm_provider.generate(prompt)
        sql = sql.strip()

        if not sql.endswith(";"):
            sql += ";"
        print("\n" + "=" * 80)
        print("RAW LLM OUTPUT")
        print(sql)
        print("=" * 80 + "\n")
        sql = SQLCleaner.clean(sql)
        print("CLEANED SQL")
        print(sql)

        return sql