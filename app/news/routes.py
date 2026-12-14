from flask import render_template
from . import news_bp
from ..models import NewsArticle

@news_bp.get("/news")
def index():
    articles = NewsArticle.query.filter_by(is_published=True).order_by(NewsArticle.created_at.desc()).all()
    return render_template("news/index.html", articles=articles)

@news_bp.get("/news/<slug>")
def detail(slug):
    article = NewsArticle.query.filter_by(slug=slug, is_published=True).first_or_404()
    return render_template("news/detail.html", article=article)
