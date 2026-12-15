from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from db import engine
from models import User

with Session(engine) as session:
    session.add(User(email="bar@test.com", name="First"))
    session.commit()

try:
    with Session(engine) as session:
        session.add(User(email="Abd@test.com", name="Second"))
        session.commit()
    print("Successful. That's unexpected.")
except IntegrityError as e:
    print("Blocked as expected:", type(e).__name__)