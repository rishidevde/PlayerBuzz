# 📊 PlayerBuzz - Sports Data Intelligence Platform

A full-stack application for aggregating, processing, and visualizing athlete-focused sports data with real-time social media integration and AI-powered insights.

## 🎯 Overview

PlayerBuzz is a three-tier system that crawls sports data from multiple sources, enriches it with AI/LLM capabilities, and presents it through an intuitive web interface. It combines web scraping, data processing, search indexing, and modern web technologies to deliver actionable sports intelligence.

## 📋 Setup & Commands

![@file:command.png](@file:command.png)

## 🏗️ Architecture

### Backend (TypeScript/Node.js)
- RESTful API with Express.js
- PostgreSQL database with migrations
- Elasticsearch for full-text search
- Redis-based message queues (BullMQ)
- LLM integration for content enrichment
- Distributed workers for async processing (classification, deduplication, enrichment)
- Content caching with trending analytics

### Crawler (Python)
- Headless browser automation with Puppeteer integration
- Multi-source web scraping (sports news, player profiles)
- Social media data collection:
  - Twitter/X API integration
  - Instagram scraping
  - YouTube metadata extraction
- DNS resolution and network resilience
- Bulk data ingestion to backend API

### Frontend (React + Vite)
- Modern SPA with TypeScript
- Multi-page application:
  - Landing page
  - Main feed with trending content
  - Player profiles and selection
  - Content detail views
  - Explore/discovery pages
- Real-time API communication
- Responsive UI with Tailwind CSS

## ✨ Key Features

- **Data Aggregation** - Unified athlete and sports content from 10+ sources
- **Social Media Integration** - Real-time Twitter, Instagram, YouTube data
- **Content Enrichment** - LLM-powered text analysis and categorization
- **Search & Discovery** - Elasticsearch-powered full-text search
- **Performance** - Optimized with caching, indexing, and database pooling
- **Scalability** - Distributed worker architecture with message queues
- **Deduplication** - Intelligent duplicate content detection and removal

## 🛠️ Tech Stack

| Component | Technologies |
|-----------|--------------|
| **Backend API** | Node.js, Express.js, TypeScript, PostgreSQL |
| **Search** | Elasticsearch |
| **Message Queue** | Redis, BullMQ |
| **LLM** | OpenAI API integration |
| **Crawler** | Python, Selenium/Puppeteer, social media APIs |
| **Frontend** | React 18, Vite, TypeScript, Tailwind CSS |
| **Infrastructure** | Docker, Docker Compose |

## 📦 Project Structure

```
sports-buzz/
├── backend/                  # Python crawler + REST API
│   ├── crawler.py            # Web scraping engine
│   ├── api.py                # REST API server
│   ├── parser.py             # Content parsing
│   ├── database.py           # Database schema & helpers
│   ├── browser.py            # Custom HTTP fetcher
│   ├── dns_resolver.py       # DNS resolution
│   ├── social/               # Social media integrations
│   ├── config/               # Configuration files
│   └── requirements.txt      # Python dependencies
│
└── frontend/                 # React web application
    ├── src/
    │   ├── pages/            # Page components
    │   ├── components/       # Reusable components
    │   ├── services/         # API client
    │   ├── data/             # Mock data
    │   ├── hooks/            # React hooks
    │   └── index.css         # Styling
    └── package.json
```

## 🚀 PROJECT SETUP AND COMMAND EXECUTION GUIDE

### Backend Setup (Python - SportsBuzz)

**Directory:** `sportsbuzz`

```bash
# First time only - install dependencies
pip install -r requirements.txt

# Setup database (seeds 38 players + 19 sports sources)
python run.py setup

# Start the API server (runs on http://localhost:8081)
python run.py api
```

### Frontend Setup (React - AthleteX)

**Directory:** `AthleteX` (open in a new terminal)

```bash
# First time only - install dependencies
npm install

# Start development server (runs on http://localhost:5173)
npm run dev
```

---

### 📚 Detailed Documentation

For more detailed information, see:
- **Backend Details**: [backend/README.md](backend/README.md)  
- **Frontend Details**: [frontend/README.md](frontend/README.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

## 📝 Features In Development

- Real-time sports notifications
- Advanced player analytics dashboard
- Predictive modeling for player performance
- Multi-language support
- Mobile application


**Status**: 🚀 Active Development
