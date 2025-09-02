import sys, os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))


from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config
from models import db
from routes import users_bp, marketplace_bp, reminders_bp, prices_bp, tips_bp, subscriptions_bp
from routes.auth import auth_bp



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ✅ Enable CORS for frontend integration
    CORS(app)

    # ✅ Initialize database
    db.init_app(app)

    # ✅ Register Blueprints
    from routes.users import users_bp
    from routes.marketplace import marketplace_bp
    from routes.reminders import reminders_bp
    from routes.prices import prices_bp
    from routes.tips import tips_bp
    
    app.register_blueprint(users_bp, url_prefix="/users")
    app.register_blueprint(marketplace_bp, url_prefix="/marketplace")
    app.register_blueprint(reminders_bp, url_prefix="/reminders")
    app.register_blueprint(prices_bp, url_prefix="/prices")
    app.register_blueprint(tips_bp, url_prefix="/tips")
    app.register_blueprint(subscriptions_bp, url_prefix="/subscriptions")
    app.register_blueprint(auth_bp, url_prefix="/auth")
    


    @app.route("/")
    def index():
        return "🌱 AgriConnect Backend is running!"

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
