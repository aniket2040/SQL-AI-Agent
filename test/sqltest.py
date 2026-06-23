from sqlalchemy import create_engine
from sqlalchemy import text

engine = create_engine(
    "postgresql+psycopg2://postgres:Aniket%402040@localhost:5432/sql-chatbot"
)

with engine.connect() as conn:
    result = conn.execute(text("SELECT 1"))
    print(result.scalar())