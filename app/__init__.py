from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='static')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///relapse_detector.db'
    app.config['SECRET_KEY'] = 'your-secret-key-change-this'
    
    db.init_app(app)
    
    with app.app_context():
        # Import models so they're registered with SQLAlchemy
        from app.models import Guardian, Child, SocialAccount, Post, HealthScore
        db.create_all()
    
    # Register blueprints
    from app.routes import main_bp
    app.register_blueprint(main_bp)
    
    return app
