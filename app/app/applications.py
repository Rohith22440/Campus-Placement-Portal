"""Application workflow: applied -> shortlisted -> interview -> selected / rejected."""
from flask import Blueprint, current_app, jsonify, request

from .models import get_db

applications_bp = Blueprint("applications", __name__)

WORKFLOW = ["applied", "shortlisted", "interview", "selected"]


@applications_bp.post("/apply")
def apply_to_company():
    data = request.get_json()
    conn = get_db(current_app.config["DATABASE"])
    conn.execute("INSERT INTO applications(student_id,company_id,status) VALUES(?,?, 'applied')",
                 (data["student_id"], data["company_id"]))
    conn.commit()
    return jsonify({"status": "applied"}), 201


@applications_bp.patch("/<int:application_id>/status")
def advance_status(application_id):
    new_status = request.get_json()["status"]
    if new_status not in WORKFLOW + ["rejected"]:
        return jsonify({"error": "Unknown application status"}), 400
    conn = get_db(current_app.config["DATABASE"])
    conn.execute("UPDATE applications SET status=? WHERE id=?", (new_status, application_id))
    conn.commit()
    return jsonify({"status": new_status})
