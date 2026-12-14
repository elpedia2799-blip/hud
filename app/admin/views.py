from flask import redirect, url_for, flash
from flask_admin import AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from flask import request
from ..models import AuditLog
from ..extensions import db

class AdminHomeView(AdminIndexView):
    @expose("/")
    def index(self):
        if not current_user.is_authenticated or current_user.role != "admin":
            return redirect(url_for("auth.login", next=request.url))
        from ..models import User, Event, ContactMessage, EventRegistration
        stats = {
            "members": User.query.filter_by(role="member").count(),
            "events": Event.query.count(),
            "messages": ContactMessage.query.count(),
            "registrations": EventRegistration.query.count()
        }
        return self.render("admin/index.html", stats=stats)

class SecureModelView(ModelView):
    can_view_details = True
    page_size = 25
    column_display_pk = False
    def is_accessible(self):
        return current_user.is_authenticated and current_user.role == "admin"
    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("auth.login", next=request.url))
    def on_model_change(self, form, model, is_created):
        if current_user.is_authenticated:
            db.session.add(AuditLog(user_id=current_user.id, action="Create" if is_created else "Update",
                                    details=f"{model.__class__.__name__}: {getattr(model, 'id', 'new')}"))
