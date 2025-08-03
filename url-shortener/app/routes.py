from flask import Blueprint, request, jsonify, redirect
from .utils import generate_short_code, is_valid_url
from .models import get_db

bp = Blueprint('routes', __name__)

@bp.route("/shorten", methods=["POST"])
def shorten():
    data = request.get_json()
    long_url = data.get("url")
    if not long_url or not is_valid_url(long_url):
        return jsonify({"error": "Invalid URL"}), 400

    db = get_db()
    short_code = generate_short_code()
    try:
        db.execute("INSERT INTO urls (original_url, short_code) VALUES (?, ?)", (long_url, short_code))
        db.commit()
    except Exception as e:
        return jsonify({"error": "Database error: " + str(e)}), 500

    return jsonify({"short_url": f"/{short_code}"}), 201

@bp.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    db = get_db()
    result = db.execute("SELECT original_url FROM urls WHERE short_code = ?", (short_code,)).fetchone()
    if not result:
        return jsonify({"error": "URL not found"}), 404
    db.execute("UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?", (short_code,))
    db.commit()
    return redirect(result['original_url'])

@bp.route("/stats/<short_code>", methods=["GET"])
def stats(short_code):
    db = get_db()
    result = db.execute("SELECT original_url, clicks, created_at FROM urls WHERE short_code = ?", (short_code,)).fetchone()
    if not result:
        return jsonify({"error": "URL not found"}), 404
    return jsonify(dict(result))
