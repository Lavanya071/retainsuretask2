from flask import Flask
from .models import init_db
from .routes import bp  # import your routes blueprint

def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE="url_shortener.db",
        SECRET_KEY="your-secret-key"  # optional
    )

    init_db()  # initialize DB

    # Register blueprint with '/api' prefix
    app.register_blueprint(bp, url_prefix='/api')

    @app.route("/")
    def health_check():
        return {"message": "URL Shortener API is running"}, 200

    return app
