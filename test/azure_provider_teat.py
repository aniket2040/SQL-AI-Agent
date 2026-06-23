import asyncio

from app.provider.llm.azure_provider import (
    AzureProvider
)


async def main():

    provider = AzureProvider()

    result = await provider.generate(
        "Return only OK"
    )

    print(result)


asyncio.run(main())