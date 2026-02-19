# run.py
from app import create_app
from app.database import db
from app.models import User
import os

print("Working directory:", os.getcwd())

flask_app = create_app()

with flask_app.app_context():
    db.create_all()

    # Seed sample users if table is empty
    if not User.query.first():
        sample_users = [
            User(name="Alice", email="alice@example.com"),
            User(name="Bob", email="bob@example.com"),
            User(name="Charlie", email="charlie@example.com")
        ]
        db.session.add_all(sample_users)
        #db.session.commit()
        print("Sample users added to database.")
    else:
        print("Users already exist. Skipping seeding.")

if __name__ == "__main__":
    flask_app.run(debug=True)
