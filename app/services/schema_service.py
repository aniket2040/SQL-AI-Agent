from app.domain.contracts import DatabaseRepository

class SchemaService:

    def __init__(
            self,
            repository: DatabaseRepository
    ):
        self._repository = repository
    async def get_schema_context(self) -> str:

        schema = await self._repository.get_schema()

        return schema
