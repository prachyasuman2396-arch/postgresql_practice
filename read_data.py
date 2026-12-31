from sqlalchemy.orm import Session
from app.database.engine import engine
from app.database.models.user import User
from app.database.models.document import Document

with Session(engine) as session:

    user = session.get(User, 3)

    for document in user.documents:
        print(document.title)