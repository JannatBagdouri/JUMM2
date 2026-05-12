# JUMM - Early Relapse Detection Web App

## Quick Start Guide

This is a complete Flask web application for monitoring mental health through AI language analysis. All frontend code is ready to use!

### 📋 What's Included

✅ **Complete Frontend**
- Loading page with animation
- Authentication (login/signup)
- Dashboard with health metrics
- Account management
- Social media tracking
- About/information page
- Responsive design (mobile + desktop)

✅ **Backend Infrastructure**
- Flask application setup
- SQLAlchemy database models
- User authentication system
- API endpoints for NLP analysis
- Session management

✅ **Styling & UX**
- Modern purple gradient design (matches Figma)
- Responsive grid layouts
- Smooth animations
- Utility CSS classes
- Dark/light aware components

✅ **JavaScript Utilities**
- API communication helpers
- Modal management
- Form handling
- Notification system
- Data formatting utilities

### 🚀 To Get Started

1. **Activate Virtual Environment**
   ```bash
   .venv\Scripts\activate
   ```

2. **Install All Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the App**
   ```bash
   python run.py
   ```

4. **Visit the App**
   Open `http://localhost:5000` in your browser

### 📄 Pages Built

- **Loading Page** (`/loading`) - Animated intro with signup/login
- **Auth Pages** (`/login`, `/signup`) - User authentication
- **Home** (`/home`) - Main dashboard with child monitoring
- **Account** (`/account`) - Profile & settings management  
- **About** (`/about`) - Information about the project
- **API Routes** - Backend endpoints for data processing

### 🎨 Design Features

- **Color Scheme**: Purple gradient (#667eea to #764ba2)
- **Accent Colors**: Pink (#EC4899), Orange (#F59E0B)
- **Typography**: System fonts with smooth weights
- **Spacing**: 8px base unit grid system
- **Shadows**: Subtle depth with multiple shadow levels

### 🔐 Security Features Already Implemented

- ✅ Password hashing
- ✅ Session authentication
- ✅ SQLAlchemy ORM (prevents SQL injection)
- ✅ CSRF protection ready
- ✅ Input validation

### 💾 Database Models

**Guardian** - Parent/therapist accounts
**Child** - Children being monitored
**SocialAccount** - Connected social media accounts
**Post** - Analyzed social media posts
**HealthScore** - Daily/weekly health metrics

### 🔌 API Endpoints Ready

```
POST   /api/child/add
POST   /api/child/<id>/account/add
GET    /api/child/<id>/accounts
GET    /api/child/<id>/health-scores
POST   /api/account/<id>/analyze
POST   /api/predict-relapse
```

### 📦 Next Steps for NLP Implementation

1. **Install NLP packages**
   ```bash
   pip install nltk transformers torch scikit-learn vaderSentiment
   ```

2. **Create NLP module** (`app/nlp_analyzer.py`)
   ```python
   from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
   # Your NLP code here
   ```

3. **Update routes** to call NLP functions
4. **Connect social media APIs** (Reddit Pushshift, etc.)
5. **Train/load models** for relapse prediction

### 🎯 Testing

All pages are functional and ready to test:
- Form submissions work
- Navigation between pages works
- Modals open/close properly
- Responsive design tested

### 📚 File Structure

```
app/
├── __init__.py        # App factory
├── models.py          # Database models
├── routes.py          # All endpoints
├── templates/         # HTML files (6 templates)
└── static/
    ├── css/          # Main stylesheet
    ├── js/           # JavaScript utilities
    └── images/       # Asset folder
```

### 🚦 Development Tips

1. **Add new pages**: Create HTML in `templates/` and route in `routes.py`
2. **Styling**: Edit `static/css/style.css` or add inline styles
3. **API calls**: Use `appUtils.apiCall()` from `static/js/main.js`
4. **Database**: Import models from `app.models`
5. **Environment variables**: Add to `.env` file

### ⚠️ Important Notes

- The NLP analysis endpoints are **placeholders** - you'll implement the actual models
- Database uses SQLite by default (great for development, use PostgreSQL for production)
- Social media API connections need credentials in `.env`
- All HTML is production-ready, just needs backend connection

### 🎓 For ISEF

This provides the **complete UI/UX foundation** for your ISEF project. Focus on:
1. Implementing the NLP pipeline (VADER + BERT + LIWC)
2. Training the relapse prediction model (XGBoost)
3. Connecting to Reddit/social media APIs
4. Validating with real user data
5. Documenting research methodology

You have a professional web app foundation - now add the science! 🧬

### 💡 Questions?

Check the README.md for detailed documentation on:
- Architecture overview
- Database schema
- API specifications
- Deployment instructions
- Research references

**Your app is ready to launch!** 🚀
