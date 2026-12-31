from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.engine import engine


with Session(engine) as session:

    result = session.execute(
        text("SELECT current_database();")
    )

    database_name = result.scalar()

    print("Connected database:", database_name)