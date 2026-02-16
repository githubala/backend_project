from app import create_app
from app.database import db

# Use a distinct variable name to avoid confusion with the `app` package
flask_app = create_app()

with flask_app.app_context():
    db.create_all()

if __name__ == "__main__":
    flask_app.run(debug=True)
