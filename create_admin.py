from app.database import SessionLocal
from app.models.user import User
from app.utils.security import hash_password

db = SessionLocal()

username = "admin"
email = "admin@library.com"
password = "Laharika@123"   # ← THIS IS NOW THE ONLY PASSWORD

existing = db.query(User).filter(User.username == username).first()
if existing:
    print("Admin already exists")
else:
    admin = User(
        username=username,
        email=email,
        hashed_password=hash_password(password),
        role="admin"
    )
    db.add(admin)
    db.commit()
    print("Admin created successfully")
