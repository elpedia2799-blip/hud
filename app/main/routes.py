from flask import render_template
from . import main_bp
from ..models import Event, NewsArticle, Announcement, Executive

@main_bp.get("/")
def home():
    events = Event.query.filter_by(is_published=True).order_by(Event.starts_at.asc()).limit(3).all()
    news = NewsArticle.query.filter_by(is_published=True).order_by(NewsArticle.created_at.desc()).limit(3).all()
    announcements = Announcement.query.filter_by(is_published=True).order_by(Announcement.created_at.desc()).limit(4).all()
    executives = Executive.query.filter_by(is_current=True).order_by(Executive.display_order.asc()).limit(4).all()
    return render_template("main/home.html", events=events, news=news, announcements=announcements, executives=executives)

@main_bp.get("/about")
def about():
    return render_template("main/about.html")

@main_bp.get("/privacy")
def privacy():
    return render_template("main/privacy.html")
