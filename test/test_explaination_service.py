import pytest

from app.services.explanation_service import (
    ExplanationService
)

from app.domain.contracts import (
    LLMProvider
)


class FakeLLMProvider(LLMProvider):

    async def generate(
        self,
        prompt: str
    ) -> str:

        return (
            "There are 25 customers."
        )


@pytest.mark.asyncio
async def test_explanation_service():

    service = ExplanationService(
        FakeLLMProvider()
    )

    result = await service.explain(
        question="How many customers?",
        sql="SELECT COUNT(*) FROM customers;",
        result=[{"count": 25}]
    )

    assert isinstance(result, str)