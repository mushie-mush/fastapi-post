# import psycopg
# from psycopg.rows import dict_row

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}/{settings.database_name}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# try:
#     conn = psycopg.connect(
#         conninfo="host=localhost port=5432 dbname=FastAPI_DB user=postgres password=root", row_factory=dict_row)
#     cursor = conn.cursor()
# except Exception as e:
#     print("Connection to database failed")
