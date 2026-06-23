from app.domain.contracts import LLMProvider


class ExplanationService:

    def __init__(
        self,
        llm_provider: LLMProvider
    ):
        self._llm_provider = llm_provider

    async def explain(
        self,
        question: str,
        sql: str,
        result: list[dict]
    ) -> str:

        prompt = f"""
You are a data analyst.

User Question:
{question}

Generated SQL:
{sql}

Query Result:
{result}

Explain the result in simple English.
Keep it concise and business-friendly.
"""

        return await (
            self._llm_provider
            .generate(prompt)
        )