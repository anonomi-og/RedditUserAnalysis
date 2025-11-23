# Reddit User Analysis Tool

A powerful web-based tool to analyze Reddit user profiles, providing insights into their activity, sentiment, political bias, and more.

## Features

- **Activity Heatmap**: Visualize posting habits by Day of Week vs. Hour of Day.
- **Sentiment Analysis**: Understand the overall tone of the user's content.
- **Political Bias Estimation**: AI-driven estimation of political leaning based on content.
- **Subreddit Stats**: See where the user is most active.
- **Content Highlights**:
    - Top Rated Post & Comment
    - Lowest Rated Post & Comment
    - Most Discussed (Controversial) Post
- **User Stats**: Karma breakdown, account age, and total activity counts.
- **Estimated Location**: AI-driven location estimation.
- **Notable Quotes**: Interesting quotes extracted from comments.

## Tech Stack

- **Backend**: Python (FastAPI), SQLAlchemy, PRAW (Reddit API), OpenAI API.
- **Frontend**: React, Recharts, Leaflet, CSS Grid.
- **Database**: SQLite.

## Prerequisites

### Option 1: Docker (Recommended for Mini PC)
- **Docker** and **Docker Compose**
- **Reddit API Credentials**: [Create an app here](https://www.reddit.com/prefs/apps) (script type).
- **OpenAI API Key**: For AI analysis.

### Option 2: Local Development
- **Python 3.8+**
- **Node.js & npm**
- **Reddit API Credentials**: [Create an app here](https://www.reddit.com/prefs/apps) (script type).
- **OpenAI API Key**: For AI analysis.

## Setup

### 🐳 Docker Setup (Recommended for Mini PC)

**Quick Start:**

1. Copy the environment template:
   ```bash
   cp .env.docker .env
   ```

2. Edit `.env` and add your API credentials:
   ```env
   REDDIT_CLIENT_ID=your_reddit_client_id
   REDDIT_CLIENT_SECRET=your_reddit_client_secret
   REDDIT_USER_AGENT=RedditUserAnalysisTool/1.0
   OPENAI_API_KEY=your_openai_api_key
   ```

3. Start the application:
   ```bash
   docker-compose up -d
   ```

4. Access the application:
   - **Frontend**: http://localhost
   - **Backend API**: http://localhost:8000
   - **API Docs**: http://localhost:8000/docs

**For detailed instructions, see:**
- 📖 [DOCKER_SETUP.md](DOCKER_SETUP.md) - Complete setup guide
- 📋 [DOCKER_QUICK_REFERENCE.md](DOCKER_QUICK_REFERENCE.md) - Command reference

**Automated Setup Scripts:**
- Windows: Run `docker-setup.bat`
- Linux/Mac: Run `./docker-setup.sh`

---

### 💻 Local Development Setup

### 1. Clone/Download the Repository
Ensure you have the project files locally.

### 2. Backend Setup

Navigate to the `backend` directory:
```bash
cd backend
```

Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Create a `.env` file in the `backend` directory (or root, depending on your setup) with the following:
```env
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=RedditUserAnalysis/1.0
OPENAI_API_KEY=your_openai_api_key
```

Run the backend server:
```bash
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`.

### 3. Frontend Setup

Open a new terminal and navigate to the `frontend` directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Run the development server:
```bash
npm run dev
```
The application will be available at `http://localhost:5173`.

## Usage

1.  Open the frontend URL (`http://localhost:5173`).
2.  Enter a Reddit username in the search bar.
3.  Click "Analyze".
4.  Wait for the analysis to complete (it may take a few seconds to fetch and process data).
5.  Explore the dashboard!

## Troubleshooting

-   **"Failed to analyze user"**: Check your API keys in `.env`. Ensure the Reddit user exists and is not banned.
-   **No Data**: If the user has no recent activity, some charts may be empty.
-   **Database Issues**: If you encounter schema errors after an update, delete `reddit_analysis.db` in the root directory and restart the backend.

## License
MIT
