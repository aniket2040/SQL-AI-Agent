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


class ChatbotService:

    def __init__(
        self,
        sql_generator: SQLGeneratorService,
        validator: SQLValidationService,
        executor: SQLExecutionService,
        explanation_service: ExplanationService
    ):
        self._sql_generator = sql_generator
        self._validator = validator
        self._executor = executor
        self._explanation_service = explanation_service

    async def process(
        self,
        question: str
    ) -> dict:

        sql = await (
            self._sql_generator
            .generate_sql(question)
        )

        is_valid, message = (
            self._validator
            .validate(sql)
        )

        if not is_valid:
            return {
                "question": question,
                "generated_sql": sql,
                "result": [],
                "explanation": "",
                "error": message
            }

        result = await (
            self._executor
            .execute(sql)
        )

        explanation = await (
            self._explanation_service
            .explain(
                question=question,
                sql=sql,
                result=result
            )
        )

        return {
            "question": question,
            "generated_sql": sql,
            "result":result,
            "explanation": explanation,
            "error" : message
        }