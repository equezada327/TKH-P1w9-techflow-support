# This file handles the connection to the SQLite database.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import DBModelBase

DATABASE_URL = "sqlite:///techflow.db"

engine = create_engine(DATABASE_URL)

DBModelBase.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)