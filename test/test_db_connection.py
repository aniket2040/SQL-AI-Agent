from sqlalchemy import text

from app.core.database import engine


def test_db_connection():

    with engine.connect() as conn:

        print("DATABASE URL")
        print(engine.url)

        result = conn.execute(
            text("SELECT current_database();")
        )

        print(
            "CURRENT DATABASE:",
            result.scalar()
        )

        result = conn.execute(
            text("SELECT * FROM customers")
        )

        rows = [
            dict(row._mapping)
            for row in result
        ]

        print("ROWS:", rows)

        assert len(rows) > 0