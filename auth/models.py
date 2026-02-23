# auth/models.py
users = []
def add_user(email, password_hash):
    users.append({
        "email": email,
        "password_hash": password_hash
    })
def find_user(email):
    for user in users:
        if user["email"] == email:
            return user
            return none

            from app import db
            from datetime import datetime

            class User(db.model):
                id = db.Column(db.integer,primary_key=True)
                email = db.Column(db.String(102),unique=True,nullable = False)
                password = db.Column(db.String(128),nullable=False)
                role = db.Column(db.String(20),nullable=False)
                created_at db.Column(db.DateTime,
                default=datetime.utcnow)