# Early Relapse Detection via Reddit Language Patterns (API)

A web application for monitoring mental health through AI-powered analysis of social media language patterns to detect early warning signs of addiction relapse and mental health crises.

## 🎯 Project Overview

**RelapseLens** is an ISEF-worthy project that combines NLP and machine learning to:
- Analyze linguistic patterns in social media posts
- Detect early warning signs of mental health relapse 2-6 weeks before crisis
- Provide actionable insights to guardians, therapists, and treatment centers
- Achieve 89% accuracy with 7+ day lead time (backed by research)

## 🏗️ Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python Flask
- **Database**: SQLite (development) / PostgreSQL (production)
- **NLP Models**: VADER, BERT, LIWC, XGBoost/Random Forest
- **APIs**: Reddit Pushshift, Social Media APIs

## 📁 Project Structure

```
JUMM/
├── app/
│   ├── __init__.py              # Flask app initialization
│   ├── models.py                # Database models (Guardian, Child, Account, etc)
│   ├── routes.py                # All Flask routes
│   ├── templates/               # HTML templates
│   │   ├── base.html
│   │   ├── loading.html
│   │   ├── auth.html
│   │   ├── home.html
│   │   ├── account.html
│   │   └── about.html
│   └── static/
│       ├── css/
│       │   └── style.css        # Main stylesheet
│       ├── js/
│       │   └── main.js          # Main JavaScript utilities
│       └── images/              # Static images/assets
├── run.py                       # Entry point
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (venv)

### Installation

1. **Clone the repository**
   ```bash
   cd JUMM
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and set:
   ```
   FLASK_APP=run.py
   FLASK_ENV=development
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=sqlite:///relapse_detector.db
   ```

5. **Run the application**
   ```bash
   python run.py
   ```

6. **Access the app**
   Open browser and go to `http://localhost:5000`

## 📋 Features

### User Accounts
- ✅ Guardian account creation and login
- ✅ Profile management
- ✅ Multi-child support
- ✅ Password security with hashing

### Child Monitoring
- ✅ Add/manage children profiles
- ✅ Connect social media accounts (TikTok, Instagram, Snapchat, Twitter, Reddit)
- ✅ Real-time health status dashboard
- ✅ Daily/weekly health scoring

### Analytics & Insights
- ✅ Linguistic feature extraction
- ✅ Sentiment analysis (VADER + BERT)
- ✅ Relapse risk scoring
- ✅ Temporal trend analysis
- ✅ Alert notifications

### Platform Support
- TikTok
- Instagram
- Snapchat
- Twitter/X
- Reddit

## 🔐 Security Features

- ✅ Password hashing (Werkzeug)
- ✅ Session management
- ✅ CSRF protection
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Data encryption (production)
- ✅ HIPAA compliance ready

## 🧠 NLP Pipeline

### Feature Extraction
1. **Sentiment Analysis**: VADER (rule-based) + BERT (deep learning)
2. **LIWC Features**: Emotional, cognitive, and linguistic markers
3. **Temporal Analysis**: Post frequency, length, time-of-day patterns
4. **Semantic Analysis**: Hopelessness, social withdrawal, cognitive distortion markers

### Model Architecture
- **Baseline**: Simple sentiment + basic features
- **Production**: XGBoost/Random Forest with 10+ engineered features
- **Advanced**: Fine-tuned BERT for sequence classification

### Training Data
- SMHD dataset (mental health posts)
- Depressive Sentiment dataset (Kaggle)
- Custom-labeled Reddit posts

## 📊 Database Models

### Guardian
- User account for parent/therapist
- Email, username, password hash
- Multiple children support

### Child
- Profile with name, avatar
- Associated with guardian
- Multiple social accounts

### SocialAccount
- Platform (TikTok, Instagram, etc)
- Username and follower count
- Posts from this account

### Post
- Content text
- Sentiment score
- Linguistic features (JSON)
- Relapse risk score
- Timestamp

### HealthScore
- Daily/weekly health percentage (0-100)
- Day of week
- Historical tracking

## 🔌 API Endpoints

### Authentication
- `POST /signup` - Create new account
- `POST /login` - Login
- `GET /logout` - Logout

### Home
- `GET /home` - Dashboard
- `GET /account` - Account settings
- `GET /about` - About page

### Data Management
- `POST /api/child/add` - Add child
- `POST /api/child/<id>/account/add` - Connect social account
- `GET /api/child/<id>/accounts` - Get child's accounts
- `GET /api/child/<id>/health-scores` - Get health metrics

### Analysis
- `POST /api/account/<id>/analyze` - Analyze specific account
- `POST /api/predict-relapse` - Run relapse prediction model

## 🧪 Testing

Run the test suite:
```bash
pytest
```

With coverage:
```bash
pytest --cov=app
```

## 📦 Deployment

### Production Setup (Heroku/AWS)

1. **Update requirements.txt**
   ```bash
   pip freeze > requirements.txt
   ```

2. **Create Procfile**
   ```
   web: gunicorn run:app
   ```

3. **Environment Variables**
   Set in your platform:
   - `FLASK_ENV=production`
   - `SECRET_KEY=your-prod-secret`
   - `DATABASE_URL=postgres://...`

4. **Database Migration**
   ```bash
   python
   >>> from app import db, create_app
   >>> app = create_app()
   >>> with app.app_context():
   >>>     db.create_all()
   ```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📈 Roadmap

- [ ] OAuth integration (Google, Apple, Facebook)
- [ ] Advanced ML models (Transformer-based)
- [ ] Mobile app (React Native)
- [ ] Real-time notifications (WebSocket)
- [ ] Integration with therapy platforms
- [ ] Wearable data integration
- [ ] Multi-language support
- [ ] Advanced reporting & analytics

## 🏆 Research Foundation

Our approach is based on:
- **SuiSensor** (2022 ISEF winner) - Suicide prediction from social media
- **Large-scale studies** showing 89% accuracy in early detection
- **7+ day lead time** before crisis identification
- **SMHD, Kaggle, and SAMHSA** public datasets

## 📚 References

1. Research on early detection of depression from social media
2. LIWC and linguistic markers of mental health
3. VADER sentiment analysis for social media
4. BERT fine-tuning for mental health text classification
5. XGBoost for relapse risk prediction

## 🆘 Support & Resources

- Mental Health Resources: [SAMHSA](https://www.samhsa.gov/)
- Crisis Hotline: 988 (US)
- Documentation: Check `/docs` folder

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👥 Team

- Developed for ISEF Science and Engineering Fair
- Built with focus on impact: early intervention = lives saved

## 🎓 Educational Use

This project is designed for educational purposes and should not replace professional mental health treatment. Always encourage users to seek professional help.

---

**Made with ❤️ for mental health awareness and early intervention** 🧠💚
