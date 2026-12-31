from app.database.engine import engine
from app.database.base import Base

# Import models so SQLAlchemy registers them
from app.database.models.user import User
from app.database.models.document import Document
Base.metadata.create_all(bind=engine)

print("Tables created successfully!")