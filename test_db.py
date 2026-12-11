from sqlalchemy import create_engine, text

url = "postgresql+psycopg2://ara:ara_dev_pw@localhost:5432/ara_db"
engine = create_engine(url)

try:
    with engine.connect() as conn:
        print("CONNECTED:", conn.execute(text("SELECT version()")).scalar())
except Exception as e:
    print("ERROR TYPE:", type(e).__name__)
    print("ERROR:", e)