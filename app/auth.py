"""Student login and registration with hashed passwords and session tokens."""
import hashlib
import os
import secrets

from flask import Blueprint, current_app, jsonify, request

from .models import get_db

auth_bp = Blueprint("auth", __name__)


def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt.hex() + "$" + digest.hex()


def verify_password(password, stored):
    salt_hex, _ = stored.split("$")
    return hash_password(password, bytes.fromhex(salt_hex)) == stored


@auth_bp.post("/register")
def register_student():
    data = request.get_json()
    conn = get_db(current_app.config["DATABASE"])
    conn.execute("INSERT INTO students(name,email,password_hash,usn,branch) VALUES(?,?,?,?,?)",
                 (data["name"], data["email"], hash_password(data["password"]), data.get("usn"), data.get("branch")))
    conn.commit()
    return jsonify({"message": "Student registered"}), 201


@auth_bp.post("/login")
def login():
    data = request.get_json()
    conn = get_db(current_app.config["DATABASE"])
    row = conn.execute("SELECT * FROM students WHERE email=?", (data["email"],)).fetchone()
    if not row or not verify_password(data["password"], row["password_hash"]):
        return jsonify({"error": "Invalid email or password"}), 401
    token = secrets.token_urlsafe(32)
    conn.execute("INSERT INTO sessions(token,student_id,created_at) VALUES(?,?,datetime('now'))", (token, row["id"]))
    conn.commit()
    return jsonify({"token": token, "student": row["name"]})
