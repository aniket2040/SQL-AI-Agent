from app.services.prompt_builder import (
    PromptBuilder
)


def test_prompt_builder():

    schema = """
TABLE: customers
 - customer_id
 - name
"""

    question = (
        "Show all customers"
    )

    prompt = (
        PromptBuilder
        .build_sql_generation_prompt(
            question,
            schema
        )
    )

    assert question in prompt
    assert schema in prompt