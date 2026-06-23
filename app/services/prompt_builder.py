class PromptBuilder:

    @staticmethod
    def build_sql_generation_prompt(
        question: str,
        schema: str
    ) -> str:

        return f"""
You are a PostgreSQL SQL generator.

DATABASE SCHEMA:
{schema}

USER QUESTION:
{question}

IMPORTANT RULES:

- Return ONLY executable PostgreSQL SQL.
- Do NOT explain.
- Do NOT think step-by-step.
- Do NOT describe the schema.
- Do NOT use markdown.
- Do NOT use ```sql blocks.
- Output must start with SELECT or WITH.
- Output must contain only SQL.

Example Output:

SELECT *
FROM customers;

Now generate the SQL:
"""