
from flask import Blueprint, jsonify
from flaskr.db import get_db

bp = Blueprint('status_api', __name__, url_prefix='/api')

@bp.route('/status')
def status():
    db = get_db()
    users = db.execute('SELECT COUNT(*) FROM user').fetchone()[0]
    jokes = db.execute('SELECT COUNT(*) FROM joke').fetchone()[0]
    return jsonify({"users": users, "jokes": jokes})
