from flask import render_template
from . import gallery_bp
from ..models import GalleryItem

@gallery_bp.get("/gallery")
def index():
    items = GalleryItem.query.order_by(GalleryItem.created_at.desc()).all()
    return render_template("gallery/index.html", items=items)
