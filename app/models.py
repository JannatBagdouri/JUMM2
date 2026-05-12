from app import db
from datetime import datetime

class Guardian(db.Model):
    __tablename__ = 'guardians'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    children = db.relationship('Child', backref='guardian', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Guardian {self.username}>'


class Child(db.Model):
    __tablename__ = 'children'
    
    id = db.Column(db.Integer, primary_key=True)
    guardian_id = db.Column(db.Integer, db.ForeignKey('guardians.id'), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    profile_image = db.Column(db.String(255), default='default.jpg')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    accounts = db.relationship('SocialAccount', backref='child', lazy=True, cascade='all, delete-orphan')
    health_scores = db.relationship('HealthScore', backref='child', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Child {self.name}>'


class SocialAccount(db.Model):
    __tablename__ = 'social_accounts'
    
    id = db.Column(db.Integer, primary_key=True)
    child_id = db.Column(db.Integer, db.ForeignKey('children.id'), nullable=False)
    platform = db.Column(db.String(50), nullable=False)  # tiktok, instagram, snapchat, etc
    username = db.Column(db.String(120), nullable=False)
    follower_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    posts = db.relationship('Post', backref='account', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<SocialAccount {self.platform}:{self.username}>'


class Post(db.Model):
    __tablename__ = 'posts'
    
    id = db.Column(db.Integer, primary_key=True)
    account_id = db.Column(db.Integer, db.ForeignKey('social_accounts.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    sentiment_score = db.Column(db.Float, default=0.0)
    linguistic_features = db.Column(db.JSON)  # Store feature dict
    relapse_risk_score = db.Column(db.Float, default=0.0)
    posted_at = db.Column(db.DateTime, nullable=False)
    analyzed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Post {self.id}>'


class HealthScore(db.Model):
    __tablename__ = 'health_scores'
    
    id = db.Column(db.Integer, primary_key=True)
    child_id = db.Column(db.Integer, db.ForeignKey('children.id'), nullable=False)
    day_of_week = db.Column(db.String(20), nullable=False)  # Monday, Tuesday, etc
    health_percentage = db.Column(db.Integer, default=0)  # 0-100
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<HealthScore {self.day_of_week}:{self.health_percentage}%>'
