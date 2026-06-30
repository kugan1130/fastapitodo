import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

current_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(current_dir, ".env")
load_dotenv(env_path)

# Try reading from .env; if it returns None, use the string directly
DATABASE_URL = os.getenv("DATABASE_URL") or "postgresql://postgres:1234@localhost:5432/fastapi_todo"

engine = create_engine(DATABASE_URL)
Base = declarative_base()
sessionLocal = sessionmaker(bind=engine, autoflush=False)

