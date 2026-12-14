from flask import Blueprint
contact_bp = Blueprint('contact', __name__)

from . import routes  # register blueprint routes
