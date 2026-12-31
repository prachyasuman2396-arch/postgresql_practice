from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database.engine import engine
from app.database.models.user import User
from app.database.models.document import Document

with Session(engine) as session:

    user = session.scalar(
        select(User).where(User.id == 1)
    )

    if user:
        print("User:", user.name)

        for document in user.documents:
            print(document.title)