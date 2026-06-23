from app.domain.contracts import (
    SQLValidator
)


class SQLValidationService:

    def __init__(
        self,
        validator: SQLValidator
    ):
        self._validator = validator

    def validate(
        self,
        query: str
    ) -> tuple[bool, str]:

        return (
            self._validator
            .validate(query)
        )