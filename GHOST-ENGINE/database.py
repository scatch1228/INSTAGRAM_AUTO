import redis
import os
from dotenv import load_dotenv

load_dotenv()

r = redis.from_url(os.getenv("REDIS_URL"), decode_reponse=True)

def can_post():
    """
    Checks if we've posted in the last 1 hour.
    Returns True if clear, False if we are on cooldown.
    """
    if r.get("cooldown"):
        return False
    r.setex("cooldown",3600,"active")
    return True