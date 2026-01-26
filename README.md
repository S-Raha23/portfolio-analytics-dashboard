📊 Market Insights & Portfolio Analytics Dashboard

A full-stack Market Insights & Portfolio Analytics Dashboard built using React and FastAPI, leveraging real market data from Yahoo Finance to construct and analyze an equal-weighted investment portfolio.

This project focuses on clean UI/UX, meaningful financial insights, and robust frontend–backend integration.

🚀 Project Overview

The application fetches 5 years of historical OHLC stock data, builds an equal-weighted portfolio of 10 assets, and provides interactive visualizations to help users understand:

Portfolio growth over time

Asset weight distribution

Individual asset contribution to returns

Overall portfolio performance trends

The dashboard is fully responsive and designed with a customer-friendly UX, following modern fintech UI patterns.

🎯 Objectives

Use real market data to generate portfolio insights

Demonstrate frontend fundamentals with strong visual hierarchy

Build meaningful financial analytics, not just charts

Showcase full-stack capability with clean architecture

Focus on usability, responsiveness, and clarity

🧱 Tech Stack
Frontend

React.js (Vite)

Recharts for data visualization

CSS Grid & Flexbox for responsive layouts

React Router for navigation

Backend

FastAPI (Python)

Pandas & NumPy for data processing

yfinance for Yahoo Finance data

REST APIs

Data

5 years of OHLC stock data

CSV-based data storage for transparency and reproducibility

📂 Project Structure
spring-street/
│
├── frontend/
│   ├── src/
│   │   ├── charts/              # Reusable chart components
│   │   ├── components/          # UI components
│   │   ├── pages/
│   │   │   └── Dashboard/        # Main dashboard page
│   │   ├── services/             # API service layer
│   │   ├── styles/
│   │   │   └── global.css        # Global styling
│   │   └── App.jsx
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes.py         # API endpoints
│   │   └── main.py               # FastAPI entry point
│   ├── scripts/
│   │   ├── fetch_market_data.py  # Yahoo Finance data fetch
│   │   └── compute_portfolio_metrics.py
│   ├── data/
│   │   ├── stocks.csv
│   │   ├── prices.csv
│   │   └── portfolio_metrics.csv
│   └── requirements.txt
│
└── README.md

📈 Portfolio Details

Portfolio Type: Equal-weighted

Number of Assets: 10

Data Period: Last 5 years

Data Source: Yahoo Finance

Example Assets Used

AAPL

MSFT

GOOGL

AMZN

META

NVDA

TSLA

JPM

JNJ

SPY

📊 Key Features & Insights
Portfolio Analytics

Portfolio value over time

Daily and cumulative returns

Asset-level contribution to portfolio returns

Asset weight distribution

Visualizations

📉 Line chart: 5-year portfolio performance

🥧 Pie chart: Asset weight allocation

📊 Bar chart: Return contribution by asset

📋 Scrollable asset explorer for quick navigation

UX / Design

Fully responsive (mobile → laptop → desktop)

Sticky insights panel for improved usability

Clean fintech-style card layout

Clear separation of analysis and navigation

🧠 Data Flow
Yahoo Finance
     ↓
Python scripts (fetch & compute)
     ↓
CSV data storage
     ↓
FastAPI REST APIs
     ↓
React frontend
     ↓
Interactive dashboard & charts

🛠️ Setup Instructions
1️⃣ Backend Setup
cd backend
python -m venv venv
venv\Scripts\activate


Install dependencies:

pip install -r requirements.txt


Fetch market data:

cd scripts
python fetch_market_data.py


Compute portfolio metrics:

python compute_portfolio_metrics.py


Start backend server:

cd ..
uvicorn app.main:app --reload


Backend runs at:

http://127.0.0.1:8000

2️⃣ Frontend Setup
cd frontend
npm install
npm run dev


Frontend runs at:

http://localhost:5173

🔗 API Endpoints
Endpoint	Description
/portfolio/metrics	Portfolio value and return metrics
/portfolio/contribution	Asset-level return contribution
/assets	Asset metadata
/asset/{ticker}	Individual asset details
🖼️ Screenshots

📌 Add screenshots here before submission

Suggested screenshots:

Full dashboard view (desktop)

Portfolio performance chart

Asset allocation pie chart

Return contribution bar chart

Example:

/screenshots/dashboard.png
/screenshots/performance.png

🎯 Evaluation Criteria Alignment
Evaluation Area	How it is Addressed
UI/UX Quality	Responsive layout, sticky insights panel, clean hierarchy
Data Visualization	Clear, meaningful charts using real data
Frontend Fundamentals	Component-based React architecture
Backend Integration	FastAPI REST APIs
Code Quality	Modular, readable, scalable structure
🧩 Design Choices

Equal-weighted portfolio for simplicity and interpretability

CSV storage for transparency and reproducibility

Sticky insights panel to improve navigation UX

No hardcoded analytics – fully data-driven

🚀 Future Improvements

Dark mode toggle

Sector-wise analysis

CAGR, volatility, Sharpe ratio

Portfolio rebalancing simulation

Deployment (Vercel + Render)

👤 Author

Soubhagya Raha

This project demonstrates:

Full-stack development

Financial data analysis

Strong UX and design sensibility

Clean, production-style architecture