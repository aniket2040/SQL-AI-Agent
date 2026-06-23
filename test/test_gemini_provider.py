import pytest

from app.provider.llm.gemini_provider import (
    GeminiProvider
)


@pytest.mark.asyncio
async def test_gemini_provider():

    provider = GeminiProvider()

    response = await provider.generate(
        "Return only the word OK"
    )

    print(response)

    assert response