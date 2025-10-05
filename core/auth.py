from core.database import SessionLocal, init_db
from core.models import User
from werkzeug.security import generate_password_hash, check_password_hash

init_db()
db = SessionLocal()

def register(email, password):
    hashed_pw = generate_password_hash(password)
    user = User(email=email, password=hashed_pw)
    db.add(user)
    db.commit()

def login(email, password):
    user = db.query(User).filter(User.email == email).first()
    if user and check_password_hash(user.password, password):
        return True
    return False
