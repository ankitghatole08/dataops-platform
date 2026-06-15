from app.models.crypto_model import Base
from app.config.database import engine

Base.metadata.create_all(engine)

print("Tables created successfully")