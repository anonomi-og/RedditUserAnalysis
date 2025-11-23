import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add backend directory to sys.path
backend_dir = Path(__file__).resolve().parent
sys.path.append(str(backend_dir.parent))

# Load env
env_path = backend_dir / '.env'
load_dotenv(dotenv_path=env_path)

def verify_db_path():
    print("\n--- Verifying Database Path ---")
    from backend.database import SQLALCHEMY_DATABASE_URL, BASE_DIR
    print(f"Base Dir: {BASE_DIR}")
    print(f"DB URL: {SQLALCHEMY_DATABASE_URL}")
    
    expected_db_path = BASE_DIR / 'reddit_analysis.db'
    if f"sqlite:///{expected_db_path}" == SQLALCHEMY_DATABASE_URL:
        print("SUCCESS: Database URL is absolute and correct.")
    else:
        print(f"FAILURE: Database URL mismatch.\nExpected: sqlite:///{expected_db_path}\nActual:   {SQLALCHEMY_DATABASE_URL}")

def verify_reddit_client():
    print("\n--- Verifying Reddit Client Error Handling ---")
    try:
        from backend.services.reddit_client import RedditClient
        client = RedditClient()
        
        # Test valid user
        print("Testing valid user 'spez'...")
        data = client.get_user_data("spez", limit=2)
        if data:
            print("SUCCESS: Fetched valid user data.")
        else:
            print("FAILURE: Failed to fetch valid user.")

        # Test invalid user (should return None)
        print("Testing invalid user 'thisuserdefinitelydoesnotexist12345'...")
        data = client.get_user_data("thisuserdefinitelydoesnotexist12345")
        if data is None:
            print("SUCCESS: Correctly returned None for non-existent user.")
        else:
            print("FAILURE: Should have returned None for non-existent user.")

    except Exception as e:
        print(f"FAILURE: Unexpected exception during verification: {e}")

if __name__ == "__main__":
    verify_db_path()
    verify_reddit_client()
