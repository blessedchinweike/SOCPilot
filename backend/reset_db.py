from app.db.database import Base, engine

# Import every model
from app.models import *

Base.metadata.create_all(bind=engine)

print("Database created successfully.")