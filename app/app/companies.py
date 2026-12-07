"""Company listings: placement drives posted by recruiters."""
from flask import Blueprint, current_app, jsonify, request

from .models import get_db

companies_bp = Blueprint("companies", __name__)


@companies_bp.get("/")
def list_companies():
    conn = get_db(current_app.config["DATABASE"])
    rows = conn.execute("SELECT * FROM companies ORDER BY drive_date").fetchall()
    return jsonify([dict(r) for r in rows])


@companies_bp.post("/")
def add_company():
    data = request.get_json()
    conn = get_db(current_app.config["DATABASE"])
    conn.execute("INSERT INTO companies(name,role,package_lpa,min_cgpa,drive_date) VALUES(?,?,?,?,?)",
                 (data["name"], data["role"], data["package_lpa"], data.get("min_cgpa", 0), data["drive_date"]))
    conn.commit()
    return jsonify({"message": "Company listing added"}), 201
