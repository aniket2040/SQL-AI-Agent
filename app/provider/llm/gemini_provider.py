from langchain_google_genai import ChatGoogleGenerativeAI

from app.core.config import settings
from app.domain.contracts import LLMProvider


class GeminiProvider(LLMProvider):

    def __init__(self):

        self._model = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0
        )

    async def generate(
        self,
        prompt: str
    ) -> str:

        response = await self._model.ainvoke(
            prompt
        )
        print("=" * 80)
        print("GEMINI PROVIDER CALLED")
        print("=" * 80)

        return response.content