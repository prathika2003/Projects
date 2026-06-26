# AI SaaS Business Analytics Assistant

A production-ready business intelligence platform that transforms raw CSV data into strategic AI-powered insights.

## Features
- **User Authentication**: Secure registration and login with session management.
- **CSV Data Processing**: Automated KPI calculation (Revenue, Orders, AOV, Growth) using Pandas.
- **Interactive Dashboards**: Dynamic charts (Line, Pie, Bar) via Chart.js.
- **AI Insights**: Deep-dive analysis powered by Groq (Llama 3) including risk factors and strategic suggestions.
- **PDF Export**: Generate professional business reports for offline sharing.
- **AI Chat Assistant**: Real-time Q&A about your specific dataset.
- **History Tracking**: Maintain a history of all uploaded reports and datasets.

## Tech Stack
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript, Chart.js, FontAwesome.
- **Backend**: Python Flask, Flask-Login, SQLAlchemy.
- **AI**: Groq API (Llama 3 model).
- **Data**: Pandas, SQLite.
- **PDF**: FPDF2.

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- Groq API Key (Get it from [console.groq.com](https://console.groq.com/))

### 2. Installation
```bash
# Clone the repository (or go to project folder)
cd AI-SaaS-Analytics

# Create a virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
1. Create a `.env` file in the root directory (template provided).
2. Add your `GROQ_API_KEY`.
3. Set a `SECRET_KEY` for Flask sessions.

### 4. Running the App
```bash
python app.py
```
The app will be available at `http://127.0.0.1:5000`.

## Deployment (Render)
1. Push your code to GitHub.
2. Create a new "Web Service" on Render.
3. Use the following settings:
   - **Runtime**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app` (Make sure to add `gunicorn` to requirements.txt)
4. Add your Environment Variables (`GROQ_API_KEY`, `SECRET_KEY`) in the Render dashboard.

## Security
- Password hashing using `scrypt`.
- Secure file upload handling.
- Environment variable protection for API keys.
- User-specific data isolation.
