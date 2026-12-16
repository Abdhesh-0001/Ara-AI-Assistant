from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from db import engine
from models import User

email = "a@test.com"

# Clean up rows left from previous runs
with Session(engine) as session:
    session.query(User).filter(User.email == email).delete()
    session.commit()

# First insert should succeed
with Session(engine) as session:
    session.add(User(email=email, name="First"))
    session.commit()
print("First insert OK")

# Second insert with the same email should be blocked
try:
    with Session(engine) as session:
        session.add(User(email=email, name="Second"))
        session.commit()
    print("No error. That's unexpected.")
except IntegrityError:
    print("Blocked as expected: IntegrityError")