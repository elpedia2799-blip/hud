from flask import render_template
from . import resources_bp
from ..models import Resource

@resources_bp.get("/resources")
def index():
    resources = Resource.query.filter_by(is_published=True).order_by(Resource.category.asc()).all()
    return render_template("resources/index.html", resources=resources)
