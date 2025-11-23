import pandas as pd
from collections import Counter
from datetime import datetime
import os
from openai import OpenAI
import json
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

class Analyzer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def analyze_hard_stats(self, data):
        posts = data.get("posts", [])
        comments = data.get("comments", [])
        all_items = posts + comments
        
        # Subreddit stats
        subreddits = [item["subreddit"] for item in all_items]
        subreddit_counts = Counter(subreddits)
        
        # Activity Heatmap
        timestamps = [item["created_utc"] for item in all_items]
        heatmap_data = []
        for ts in timestamps:
            dt = datetime.fromtimestamp(ts)
            heatmap_data.append({
                "day": dt.strftime("%A"), # Monday, Tuesday...
                "hour": dt.hour # 0-23
            })
        
        # Aggregate heatmap (Day, Hour) -> Count
        heatmap_counts = Counter([(x["day"], x["hour"]) for x in heatmap_data])
        
        # Ensure all Day/Hour combinations exist
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        formatted_heatmap = []
        for day in days:
            for hour in range(24):
                formatted_heatmap.append({
                    "day": day,
                    "hour": hour,
                    "value": heatmap_counts.get((day, hour), 0)
                })

        # Activity Timeline (Month-Year)
        timeline_data = {}
        for item in all_items:
            dt = datetime.fromtimestamp(item["created_utc"])
            key = dt.strftime("%Y-%m") # 2023-10
            if key not in timeline_data:
                timeline_data[key] = {"date": key, "posts": 0, "comments": 0}
            
            if item in posts:
                timeline_data[key]["posts"] += 1
            else:
                timeline_data[key]["comments"] += 1
        
        # Sort by date
        activity_timeline = sorted(timeline_data.values(), key=lambda x: x["date"])

        # Word Cloud
        # Simple stop words list
        STOP_WORDS = set(['the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i', 'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at', 'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she', 'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their', 'what', 'so', 'up', 'out', 'if', 'about', 'who', 'get', 'which', 'go', 'me', 'when', 'make', 'can', 'like', 'time', 'no', 'just', 'him', 'know', 'take', 'people', 'into', 'year', 'your', 'good', 'some', 'could', 'them', 'see', 'other', 'than', 'then', 'now', 'look', 'only', 'come', 'its', 'over', 'think', 'also', 'back', 'after', 'use', 'two', 'how', 'our', 'work', 'first', 'well', 'way', 'even', 'new', 'want', 'because', 'any', 'these', 'give', 'day', 'most', 'us', 'is', 'are', 'was', 'were', 'has', 'had', 'been'])
        
        text_content = " ".join([p.get('title', '') + " " + p.get('text', '') for p in posts] + [c.get('body', '') for c in comments])
        words = [w.lower() for w in text_content.split() if w.isalpha()]
        filtered_words = [w for w in words if w not in STOP_WORDS and len(w) > 3]
        word_counts = Counter(filtered_words).most_common(50)
        word_cloud = [{"text": word, "value": count} for word, count in word_counts]

        # Content Highlights
        def get_best_item(items, key, reverse=True):
            if not items: return None
            return sorted(items, key=lambda x: x.get(key, 0), reverse=reverse)[0]

        top_post = get_best_item(posts, "score", True)
        top_comment = get_best_item(comments, "score", True)
        lowest_post = get_best_item(posts, "score", False)
        lowest_comment = get_best_item(comments, "score", False)
        
        # Controversial: High comments but maybe low score? Or just most comments.
        # Reddit API doesn't give upvote/downvote ratio easily in this listing without extra calls.
        # We'll use "Most Discussed" (num_comments) as a proxy for interesting/controversial.
        most_discussed_post = get_best_item(posts, "num_comments", True)

        content_highlights = {
            "top_post": top_post,
            "top_comment": top_comment,
            "lowest_post": lowest_post,
            "lowest_comment": lowest_comment,
            "most_discussed_post": most_discussed_post
        }

        # User Info
        user_info = {
            "comment_karma": data.get("comment_karma"),
            "link_karma": data.get("link_karma"),
            "account_created": data.get("account_created"),
            "total_posts": len(posts),
            "total_comments": len(comments)
        }

        return {
            "subreddit_stats": dict(subreddit_counts.most_common(20)),
            "activity_heatmap": formatted_heatmap,
            "post_count": len(posts),
            "comment_count": len(comments),
            "content_highlights": content_highlights,
            "user_info": user_info,
            "activity_timeline": activity_timeline,
            "word_cloud": word_cloud
        }

    def analyze_with_llm(self, data):
        # Prepare text for LLM (truncate if necessary to save tokens/cost)
        # We'll take a sample of posts and comments
        
        posts_text = "\n".join([f"Post in r/{p['subreddit']}: {p['title']} - {p['text'][:200]}" for p in data['posts'][:20]])
        comments_text = "\n".join([f"Comment in r/{c['subreddit']}: {c['body'][:200]}" for c in data['comments'][:20]])
        
        prompt = f"""
        Analyze the following Reddit user activity and provide a JSON profile.
        
        User: {data['username']}
        
        Posts Sample:
        {posts_text}
        
        Comments Sample:
        {comments_text}
        
        Output strictly valid JSON with the following keys:
        - "sentiment_analysis": {{ "overall": "positive/neutral/negative", "details": "short explanation" }}
        - "political_bias": "Left/Right/Center/None" (estimate based on content)
        - "estimated_location": {{ "name": "City/Country or Unknown", "lat": 0.0, "lng": 0.0 }} (approximate if possible, else null)
        - "notable_quotes": ["quote 1", "quote 2", "quote 3"] (3 interesting/representative quotes from the user)
        - "estimated_age": "range" (e.g., "20-30", based on writing style/references)
        - "personality_profile": {{ "Openness": 1-10, "Conscientiousness": 1-10, "Extraversion": 1-10, "Agreeableness": 1-10, "Neuroticism": 1-10 }} (Estimate Big 5 traits)
        - "interaction_scores": {{ "toxicity": 0-100, "wholesomeness": 0-100 }} (Estimate based on tone)
        - "subreddit_categories": [ {{ "name": "Category Name", "size": 10, "children": [ {{ "name": "r/subreddit", "size": 5 }} ] }} ] (Group the user's top subreddits into 3-5 high-level categories for a treemap. 'size' should be roughly proportional to activity level or just use counts if available in context, otherwise estimate importance 1-10)
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini", # Cost effective
                messages=[
                    {"role": "system", "content": "You are a helpful data analyst. Output only valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            return json.loads(content)
        except Exception as e:
            print(f"LLM Analysis failed: {e}")
            return {
                "sentiment_analysis": {"overall": "Unknown", "details": "Analysis failed"},
                "political_bias": "Unknown",
                "estimated_location": None,
                "notable_quotes": [],
                "estimated_age": "Unknown",
                "personality_profile": {},
                "interaction_scores": {"toxicity": 0, "wholesomeness": 0},
                "subreddit_categories": []
            }
