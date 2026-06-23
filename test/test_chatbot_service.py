import pytest

from app.domain.contracts import (
    LLMProvider,
    SQLValidator,
    DatabaseRepository
)

from app.services.schema_service import (
    SchemaService
)

from app.services.sql_generator_service import (
    SQLGeneratorService
)

from app.services.sql_validation_service import (
    SQLValidationService
)

from app.services.sql_execution_service import (
    SQLExecutionService
)

from app.services.explanation_service import (
    ExplanationService
)

from app.services.chatbot_service import (
    ChatbotService
)


# ---------------------------
# Fake Database Repository
# ---------------------------
class FakeRepository(DatabaseRepository):

    async def execute_query(
        self,
        query: str
    ):
        return [
            {
                "customer_name": "Aniket"
            }
        ]

    async def get_schema(self):
        return """
        TABLE customers
        (
            customer_id INT,
            customer_name VARCHAR
        )
        """

    async def get_contracts(self):
        return []


# ---------------------------
# Fake LLM
# ---------------------------
class FakeLLMProvider(LLMProvider):

    async def generate(
        self,
        prompt: str
    ) -> str:

        # SQL Generation Prompt
        if "Database Schema" in prompt:
            return """
            SELECT customer_name
            FROM customers;
            """

        # Explanation Prompt
        return """
        Found one customer named Aniket.
        """


# ---------------------------
# Fake Validator
# ---------------------------
class FakeValidator(SQLValidator):

    def validate(
        self,
        query: str
    ):
        return (
            True,
            "Valid SQL"
        )


# ---------------------------
# Test
# ---------------------------
@pytest.mark.asyncio
async def test_chatbot_service():

    repository = FakeRepository()

    schema_service = (
        SchemaService(repository)
    )

    llm_provider = (
        FakeLLMProvider()
    )

    sql_generator = (
        SQLGeneratorService(
            llm_provider,
            schema_service
        )
    )

    validator_service = (
        SQLValidationService(
            FakeValidator()
        )
    )

    executor_service = (
        SQLExecutionService(
            repository
        )
    )

    explanation_service = (
        ExplanationService(
            llm_provider
        )
    )

    chatbot_service = (
        ChatbotService(
            sql_generator=sql_generator,
            validator=validator_service,
            executor=executor_service,
            explanation_service=explanation_service
        )
    )

    response = await chatbot_service.process(
        "Show all customers"
    )

    assert response["question"] == (
        "Show all customers"
    )

    assert "SELECT" in (
        response["generated_sql"]
        .upper()
    )

    assert len(
        response["result"]
    ) > 0

    assert (
        "Aniket"
        in response["explanation"]
    )