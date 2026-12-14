import os
import click
from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix
from flask_admin import Admin
from flask_admin.theme import Bootstrap4Theme
from .extensions import db, migrate, login_manager, csrf, mail
from .models import User

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")
    # Render terminates HTTPS at its proxy; preserve the public scheme and host.
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"

    from .main import main_bp
    from .auth import auth_bp
    from .members import members_bp
    from .executives import executives_bp
    from .events import events_bp
    from .news import news_bp
    from .resources import resources_bp
    from .gallery import gallery_bp
    from .contact import contact_bp

    for bp in (main_bp, auth_bp, members_bp, executives_bp, events_bp,
               news_bp, resources_bp, gallery_bp, contact_bp):
        app.register_blueprint(bp)

    from .admin.views import SecureModelView, AdminHomeView
    from .models import (MemberProfile, Executive, Event, Announcement,
                         NewsArticle, Resource, GalleryItem, ContactMessage,
                         AuditLog, SiteSetting, EventRegistration)
    admin = Admin(app, name="HUDÀ Admin", index_view=AdminHomeView(name="Dashboard"),
                  theme=Bootstrap4Theme(swatch="flatly"))
    for model, label in [
        (User, "Users"), (MemberProfile, "Member profiles"), (Executive, "Executives"),
        (Event, "Events"), (EventRegistration, "Event registrations"),
        (Announcement, "Announcements"), (NewsArticle, "News articles"),
        (Resource, "Resources"), (GalleryItem, "Gallery"),
        (ContactMessage, "Contact messages"), (AuditLog, "Audit logs"),
        (SiteSetting, "Site settings")
    ]:
        admin.add_view(SecureModelView(model, db.session, name=label))

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.context_processor
    def inject_site():
        return {"site_name": app.config["SITE_NAME"]}

    @app.cli.command("create-admin")
    @click.option("--name", prompt="Full name")
    @click.option("--email", prompt="Email")
    @click.password_option()
    def create_admin(name, email, password):
        email = email.strip().lower()
        if User.query.filter_by(email=email).first():
            click.echo("An account with that email already exists.")
            return
        user = User(full_name=name.strip(), email=email, role="admin", is_verified=True)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        click.echo(f"Administrator created: {email}")

    @app.cli.command("init-db")
    def init_db():
        db.create_all()
        click.echo("Database tables created.")

    return app
