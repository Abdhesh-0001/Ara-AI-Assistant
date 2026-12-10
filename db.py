import os
from sqlalchemy import create_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://ara:ara_dev_pw@host.docker.internal:5432/ara_db",
)

engine = create_engine(DATABASE_URL)