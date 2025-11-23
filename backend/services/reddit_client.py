import praw
import os
from dotenv import load_dotenv

from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

class RedditClient:
    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT", "RedditUserAnalysisTool/1.0"),
        )

    def get_user_data(self, username: str, limit: int = 100):
        user = self.reddit.redditor(username)
        # Force fetch to check existence
        try:
            _ = user.id
        except Exception:
            # If we can't get the ID, the user likely doesn't exist or is banned
            return None
        
        posts = []
        comments = []
        
        # Fetch submissions
        for submission in user.submissions.new(limit=limit):
            posts.append({
                "id": submission.id,
                "title": submission.title,
                "text": submission.selftext,
                "subreddit": submission.subreddit.display_name,
                "created_utc": submission.created_utc,
                "score": submission.score,
                "num_comments": submission.num_comments,
                "url": submission.url
            })
            
        # Fetch comments
        for comment in user.comments.new(limit=limit):
            comments.append({
                "id": comment.id,
                "body": comment.body,
                "subreddit": comment.subreddit.display_name,
                "created_utc": comment.created_utc,
                "score": comment.score,
                "link_title": comment.link_title
            })
            
        return {
            "username": user.name,
            "account_created": user.created_utc,
            "comment_karma": user.comment_karma,
            "link_karma": user.link_karma,
            "posts": posts,
            "comments": comments
        }
