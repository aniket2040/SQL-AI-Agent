from app.domain.contracts import (
    DatabaseRepository
)


class SQLExecutionService:

    def __init__(
        self,
        repository: DatabaseRepository
    ):
        self._repository = repository

    async def execute(
        self,
        query: str
    ) -> list[dict]:

        return await (
            self._repository
            .execute_query(query)
        )