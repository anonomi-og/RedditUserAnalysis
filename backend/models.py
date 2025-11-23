from sqlalchemy import Column, Integer, String, JSON, DateTime
from sqlalchemy.sql import func
from database import Base

class UserAnalysis(Base):
    __tablename__ = "user_analysis"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Storing analysis results as JSON blobs for flexibility
    sentiment_analysis = Column(JSON)
    subreddit_stats = Column(JSON)
    political_bias = Column(String)
    activity_heatmap = Column(JSON)
    estimated_location = Column(JSON) # {lat, lng, name}
    notable_quotes = Column(JSON) # List of strings
    estimated_age = Column(String)
    
    # New fields for enhanced analysis
    content_highlights = Column(JSON) # {top_post, top_comment, etc.}
    user_info = Column(JSON) # {karma, account_age, etc.}
    
    # Raw data summary (optional, maybe just store counts)
    post_count = Column(Integer)
    comment_count = Column(Integer)

    # New Visuals Data
    activity_timeline = Column(JSON) # List of {date, posts, comments}
    personality_profile = Column(JSON) # {openness, conscientiousness, etc.}
    word_cloud = Column(JSON) # List of {text, value}
    interaction_scores = Column(JSON) # {toxicity, wholesomeness}
    subreddit_categories = Column(JSON) # Tree structure for treemap
