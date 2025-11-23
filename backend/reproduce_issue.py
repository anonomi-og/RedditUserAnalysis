import os
from pathlib import Path
from dotenv import load_dotenv
import sys

# Add backend directory to sys.path to allow imports
backend_dir = Path(__file__).resolve().parent
sys.path.append(str(backend_dir.parent))

# 1. Check .env loading
env_path = backend_dir / '.env'
print(f"Checking .env at: {env_path}")
if env_path.exists():
    print(".env file found.")
    load_dotenv(dotenv_path=env_path)
    client_id = os.getenv("REDDIT_CLIENT_ID")
    client_secret = os.getenv("REDDIT_CLIENT_SECRET")
    print(f"REDDIT_CLIENT_ID present: {bool(client_id)}")
    print(f"REDDIT_CLIENT_SECRET present: {bool(client_secret)}")
else:
    print(".env file NOT found!")

# 2. Test Reddit Client
try:
    from backend.services.reddit_client import RedditClient
    print("\nInitializing RedditClient...")
    client = RedditClient()
    print("Fetching user 'spez'...")
    data = client.get_user_data("spez", limit=5)
    if data:
        print("Successfully fetched user data!")
        print(f"Username: {data['username']}")
    else:
        print("Failed to fetch user data (returned None).")
except Exception as e:
    print(f"Error testing RedditClient: {e}")

# 3. Check DB Path
from backend.database import SQLALCHEMY_DATABASE_URL
print(f"\nDatabase URL: {SQLALCHEMY_DATABASE_URL}")
print(f"Current Working Directory: {os.getcwd()}")
db_path = Path("reddit_analysis.db").resolve()
print(f"Expected DB file at CWD: {db_path}")
print(f"File exists: {db_path.exists()}")
