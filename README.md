# 📊 Market Insights & Portfolio Analytics Dashboard

A full-stack **Market Insights & Portfolio Analytics Dashboard** built using **React** and **FastAPI**, leveraging real market data from **Yahoo Finance** to construct and analyze an **equal-weighted investment portfolio**.

This project focuses on **clean UI/UX**, **meaningful financial insights**, and **robust frontend–backend integration**, following modern fintech design patterns.

## 🖼️ Portfolio Performance
![Portfolio Performance](screenshots/Portfolio_Performance.jpeg)

## 🖼️ Individual Asset Performance
![Individual Asset Performance](screenshots/Individual_Asset_Performance.jpeg)

## 🖼️ Return Contribution and Explore Assets 
![Return Contribution and Explore Assets](screenshots/Return_Contribution_and_Explore_Assets.jpeg)


---

## 🚀 Project Overview

The application fetches **5 years of historical OHLC stock data**, builds an **equal-weighted portfolio of 10 assets**, and provides interactive visualizations to help users understand:

- Portfolio growth over time  
- Asset weight distribution  
- Individual asset contribution to returns  
- Overall portfolio performance trends  

The dashboard is fully responsive and designed with a **customer-friendly UX**, making insights easy to explore and interpret.

---

## 🎯 Objectives

- Use real market data to generate actionable portfolio insights  
- Demonstrate frontend fundamentals with strong visual hierarchy  
- Build meaningful financial analytics (not just charts)  
- Showcase full-stack capability with clean architecture  
- Focus on usability, responsiveness, and clarity  

---

## 🧱 Tech Stack

### Frontend
- React.js (Vite)
- Recharts (data visualization)
- CSS Grid & Flexbox (responsive layouts)
- React Router

### Backend
- FastAPI (Python)
- Pandas & NumPy
- yfinance (Yahoo Finance)
- REST APIs

### Data
- 5 years of historical OHLC stock data
- CSV-based storage for transparency and reproducibility

---

## 📂 Project Structure

```text
portfolio-analytics-dashboard/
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



Portfolio Details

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

Line chart: 5-year portfolio performance

Pie chart: asset weight allocation

Bar chart: return contribution by asset

Scrollable asset explorer for quick navigation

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
