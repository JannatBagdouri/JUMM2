from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from app import db
from app.models import Guardian, Child, SocialAccount, HealthScore, Post
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json

main_bp = Blueprint('main', __name__)

# Auth Routes
@main_bp.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('main.home'))
    return redirect(url_for('main.loading'))

@main_bp.route('/loading')
def loading():
    if 'user_id' in session:
        return redirect(url_for('main.home'))
    return render_template('loading.html')

@main_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if Guardian.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        if Guardian.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        guardian = Guardian(
            username=username,
            email=email,
            password=generate_password_hash(password)
        )
        db.session.add(guardian)
        db.session.commit()
        
        session['user_id'] = guardian.id
        session['username'] = guardian.username
        return jsonify({'success': True, 'redirect': url_for('main.home')})
    
    return render_template('auth.html', mode='signup')

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        guardian = Guardian.query.filter_by(username=username).first()
        
        if guardian and check_password_hash(guardian.password, password):
            session['user_id'] = guardian.id
            session['username'] = guardian.username
            return jsonify({'success': True, 'redirect': url_for('main.home')})
        
        return jsonify({'error': 'Invalid credentials'}), 401
    
    return render_template('auth.html', mode='login')

@main_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.loading'))

# Main App Routes
@main_bp.route('/home')
def home():
    if 'user_id' not in session:
        return redirect(url_for('main.loading'))
    
    guardian = Guardian.query.get(session['user_id'])
    children = Child.query.filter_by(guardian_id=session['user_id']).all()
    
    return render_template('home.html', guardian=guardian, children=children)

@main_bp.route('/account')
def account():
    if 'user_id' not in session:
        return redirect(url_for('main.loading'))
    
    guardian = Guardian.query.get(session['user_id'])
    children = Child.query.filter_by(guardian_id=session['user_id']).all()
    
    return render_template('account.html', guardian=guardian, children=children)

@main_bp.route('/about')
def about():
    if 'user_id' not in session:
        return redirect(url_for('main.loading'))
    
    return render_template('about.html')

# API Routes
@main_bp.route('/api/child/add', methods=['POST'])
def add_child():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    child = Child(
        guardian_id=session['user_id'],
        name=data.get('name')
    )
    db.session.add(child)
    db.session.commit()
    
    return jsonify({'success': True, 'child_id': child.id})

@main_bp.route('/api/child/<int:child_id>/account/add', methods=['POST'])
def add_social_account(child_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    account = SocialAccount(
        child_id=child_id,
        platform=data.get('platform'),
        username=data.get('username'),
        follower_count=data.get('follower_count', 0)
    )
    db.session.add(account)
    db.session.commit()
    
    return jsonify({'success': True, 'account_id': account.id})

@main_bp.route('/api/child/<int:child_id>/health-scores', methods=['GET'])
def get_health_scores(child_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    scores = HealthScore.query.filter_by(child_id=child_id).all()
    
    return jsonify({
        'scores': [{
            'day': score.day_of_week,
            'percentage': score.health_percentage
        } for score in scores]
    })

@main_bp.route('/api/child/<int:child_id>/accounts', methods=['GET'])
def get_child_accounts(child_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    accounts = SocialAccount.query.filter_by(child_id=child_id).all()
    
    return jsonify({
        'accounts': [{
            'id': acc.id,
            'platform': acc.platform,
            'username': acc.username,
            'follower_count': acc.follower_count
        } for acc in accounts]
    })

@main_bp.route('/api/account/<int:account_id>/analyze', methods=['POST'])
def analyze_account(account_id):
    """
    Placeholder for NLP analysis.
    In production, this would:
    1. Fetch posts from social media API
    2. Run VADER/BERT sentiment analysis
    3. Extract LIWC features
    4. Generate relapse risk score
    """
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    
    # Mock analysis result
    result = {
        'sentiment_score': 0.65,
        'relapse_risk': 'low',  # low, medium, high
        'linguistic_markers': {
            'hopelessness': 0.2,
            'social_withdrawal': 0.15,
            'cognitive_distortion': 0.1
        },
        'recommendation': 'Monitor for changes in posting patterns'
    }
    
    return jsonify(result)

@main_bp.route('/api/predict-relapse', methods=['POST'])
def predict_relapse():
    """
    Main NLP prediction endpoint.
    Takes user posts and returns relapse risk prediction.
    """
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    posts = data.get('posts', [])
    
    # Placeholder for model prediction
    # In production:
    # 1. Load trained BERT/XGBoost model
    # 2. Preprocess posts
    # 3. Extract features
    # 4. Generate predictions
    
    result = {
        'overall_risk': 'low',
        'confidence': 0.87,
        'timeline': '4-6 weeks',
        'recommendations': [
            'Increase monitoring frequency',
            'Consider intervention if risk increases',
            'Track linguistic changes over time'
        ]
    }
    
    return jsonify(result)
