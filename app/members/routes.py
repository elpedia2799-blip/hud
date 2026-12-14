from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..extensions import db
from ..models import Event, EventRegistration, Announcement, AuditLog
from . import members_bp

@members_bp.get("/member/dashboard")
@login_required
def dashboard():
    announcements = Announcement.query.filter_by(is_published=True).order_by(Announcement.created_at.desc()).limit(5).all()
    registrations = EventRegistration.query.filter_by(user_id=current_user.id).order_by(EventRegistration.registered_at.desc()).all()
    return render_template("members/dashboard.html", announcements=announcements, registrations=registrations)

@members_bp.route("/member/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        current_user.full_name = request.form.get("full_name", "").strip()[:140]
        current_user.profile.phone = request.form.get("phone", "").strip()[:40]
        current_user.profile.institution = request.form.get("institution", "").strip()[:160]
        current_user.profile.programme = request.form.get("programme", "").strip()[:160]
        current_user.profile.year_group = request.form.get("year_group", "").strip()[:40]
        db.session.commit()
        flash("Your profile has been updated.", "success")
        return redirect(url_for("members.profile"))
    return render_template("members/profile.html")
