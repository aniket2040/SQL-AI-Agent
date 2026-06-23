from openai import AsyncOpenAI

from app.core.config import settings
from app.domain.contracts import LLMProvider


class AzureProvider(LLMProvider):

    def __init__(self):

        self.client = AsyncOpenAI(
            base_url=settings.AZURE_PHI_4_REASONING_ENDPOINT,
            api_key=settings.AZURE_PHI_4_REASONING_API_KEY
        )

        self.model_name = (
            settings.PHI_4_REASONING_DEPLOYMENT_NAME
        )

    async def generate(
        self,
        prompt: str
    ) -> str:

        response = await self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        print("=" * 80)
        print("AZURE PROVIDER CALLED")
        print("=" * 80)

        return response.choices[0].message.content