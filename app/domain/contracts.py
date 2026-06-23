from abc import ABC, abstractmethod

class LLMProvider(ABC):
    """
    Contract for any LLM provider
    Implementation:
     - Azure OpenAI
     - Gemini
    """
    @abstractmethod
    def generate(
            self,
            prompt: str
    ) -> str:
        pass



class SQLValidator(ABC):

    """
    Contract for any SQLValidator engine.
    Implementation:
    - SQLGlot
    - Custom Validator
    """
    @abstractmethod
    def validate(
            self,
            query: str
    ) -> tuple[bool, str]:
        pass


class DatabaseRepository(ABC):
    """
    Contract for any database Implementation.
    Implementation:
    - PostgreSQL
    """
    @abstractmethod
    async def execute_query(
            self,
            query: str
    ) -> list[dict]:
        pass
    @abstractmethod
    async def get_schema(self) -> str:
        pass


class ExplanationProvider(ABC):
    """
    Contract for any ressult Explanation provider.
    """
    @abstractmethod
    async def explain(
            self,
            question: str,
            sql: str,
            result: list[dict]
    ) ->str:
        pass