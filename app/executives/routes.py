from flask import render_template
from . import executives_bp
from ..models import Executive

@executives_bp.get("/executives")
def index():
    executives = Executive.query.filter_by(is_current=True).order_by(Executive.display_order.asc()).all()
    return render_template("executives/index.html", executives=executives)
