from app.provider.database.postgres_repository import (
    PostgresRepository
)

from app.provider.llm.gemini_provider import (
    GeminiProvider
)


from app.provider.validator.sqlglot_validator import (
    SQLGlotValidator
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

from app.provider.llm.azure_provider import (
    AzureProvider
)
def get_chatbot_service():

    repository = PostgresRepository()

    sql_llm = GeminiProvider()
    explanation_llm  = AzureProvider()

    schema_service = SchemaService(
        repository
    )

    sql_generator = SQLGeneratorService(
        sql_llm,
        schema_service
    )

    validator = SQLValidationService(
        SQLGlotValidator()
    )

    executor = SQLExecutionService(
        repository
    )

    explanation_service = (
        ExplanationService(
            explanation_llm
        )
    )

    return ChatbotService(
        sql_generator=sql_generator,
        validator=validator,
        executor=executor,
        explanation_service=explanation_service
    )