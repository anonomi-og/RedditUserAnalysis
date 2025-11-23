from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, database
from services.reddit_client import RedditClient
from services.analyzer import Analyzer
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Reddit User Analysis API")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for Docker deployment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

reddit_client = RedditClient()
analyzer = Analyzer()

@app.get("/")
def read_root():
    return {"message": "Reddit User Analysis API is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/analyze/{username}")
def analyze_user(username: str, db: Session = Depends(database.get_db)):
    # Check cache first
    db_user = db.query(models.UserAnalysis).filter(models.UserAnalysis.username == username).first()
    if db_user:
        return db_user

    # Fetch data
    try:
        data = reddit_client.get_user_data(username)
    except Exception as e:
        # Log the actual error for debugging
        print(f"Error analyzing user {username}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to analyze user: {str(e)}")

    if not data:
        raise HTTPException(status_code=404, detail="User not found (or account is suspended/deleted)")

    # Analyze
    hard_stats = analyzer.analyze_hard_stats(data)
    llm_stats = analyzer.analyze_with_llm(data)

    # Save to DB
    new_analysis = models.UserAnalysis(
        username=username,
        sentiment_analysis=llm_stats.get("sentiment_analysis"),
        subreddit_stats=hard_stats.get("subreddit_stats"),
        political_bias=llm_stats.get("political_bias"),
        activity_heatmap=hard_stats.get("activity_heatmap"),
        estimated_location=llm_stats.get("estimated_location"),
        notable_quotes=llm_stats.get("notable_quotes"),
        estimated_age=llm_stats.get("estimated_age"),
        post_count=hard_stats.get("post_count"),
        comment_count=hard_stats.get("comment_count"),
        content_highlights=hard_stats.get("content_highlights"),
        user_info=hard_stats.get("user_info"),
        activity_timeline=hard_stats.get("activity_timeline"),
        word_cloud=hard_stats.get("word_cloud"),
        personality_profile=llm_stats.get("personality_profile"),
        interaction_scores=llm_stats.get("interaction_scores"),
        subreddit_categories=llm_stats.get("subreddit_categories")
    )
    
    db.add(new_analysis)
    db.commit()
    db.refresh(new_analysis)
    
    return new_analysis

@app.get("/history")
def get_history(skip: int = 0, limit: int = 10, db: Session = Depends(database.get_db)):
    users = db.query(models.UserAnalysis).order_by(models.UserAnalysis.updated_at.desc()).offset(skip).limit(limit).all()
    return users
