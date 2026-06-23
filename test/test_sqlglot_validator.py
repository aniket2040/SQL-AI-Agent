from app.provider.validator.sqlglot_validator import (
    SQLGlotValidator
)


def test_valid_sql():

    validator = SQLGlotValidator()

    is_valid, message = (
        validator.validate(
            "SELECT * FROM customers;"
        )
    )

    assert is_valid is True


def test_invalid_sql():

    validator = SQLGlotValidator()

    is_valid, message = (
        validator.validate(
            "SELEC FROM"
        )
    )

    assert is_valid is False