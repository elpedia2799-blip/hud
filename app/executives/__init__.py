from flask import Blueprint
executives_bp = Blueprint('executives', __name__)

from . import routes  # register blueprint routes
