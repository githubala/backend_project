# app/routes/users.py

from flask import Blueprint, jsonify, request
from ..models import User
from ..database import db

users_bp = Blueprint("users", __name__)

# GET all users
@users_bp.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])


# POST create new user
@users_bp.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")

    # Basic validation
    if not name or not email:
        return jsonify({"error": "Name and email are required"}), 400

    # Check if email already exists
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "Email already exists"}), 400

    new_user = User(name=name, email=email)

    db.session.add(new_user)
    db.session.commit()

    return jsonify(new_user.to_dict()), 201
