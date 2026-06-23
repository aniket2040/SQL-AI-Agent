from pydantic.v1.schema import schema
from sqlalchemy import inspect, text
from sqlalchemy.engine import result, row

from app.core.database import engine
from app.domain.contracts import DatabaseRepository

class PostgresRepository(DatabaseRepository):

    async def execute_query(
            self,
            query: str
    ) -> list[dict]:
        print("=" * 80)
        print("DATABASE URL")
        print(engine.url)
        print("=" * 80)
        with engine.connect() as connection:

            result = connection.execute(
                text(query)
            )

            rows = [
                dict(row._mapping)
                for row in result
            ]
            return rows

    async def get_schema(self) -> str:
        inspector = inspect(engine)

        schema_lines = []

        tables = inspector.get_table_names()

        for table in tables:

            schema_lines.append(
                f"TABEL {table}"
            )

            columns = inspector.get_columns(
                table
            )
            for column in columns:
                column_name = column["name"]

                column_type = str(
                    column["type"]
                )

                schema_lines.append(
                    f" -{column_name} ( {column_type} )"
                )

                schema_lines.append("")
        return "\n".join(schema_lines)