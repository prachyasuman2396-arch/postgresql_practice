from sqlalchemy.orm import Session

from app.database.engine import engine
from app.database.models.user import User
from app.database.models.document import Document


with Session(engine) as session:

    user = User(
        name="Prachya",
        email="prachya@gmail.com"
    )

    document1 = Document(
        title="AI Research",
        file_name="research.pdf",
        file_path="/uploads/research.pdf",
        status="uploaded"
    )

    document2 = Document(
        title="Machine Learning",
        file_name="ml.pdf",
        file_path="/uploads/ml.pdf",
        status="uploaded"
    )

    user.documents.append(document1)
    user.documents.append(document2)

    session.add(user)

    session.commit()

    print("User and documents inserted successfully!")