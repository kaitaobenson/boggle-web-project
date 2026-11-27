from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.seed1 import apply_seed

engine = create_engine(
    "sqlite:///database.db",
    echo=True
)

SessionLocal = sessionmaker(bind=engine)