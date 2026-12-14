from flask import Blueprint
resources_bp = Blueprint('resources', __name__)

from . import routes  # register blueprint routes
