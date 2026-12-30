import redis
import json
import hashlib
import os


# ============================================================
# REDIS CONFIGURATION
# ============================================================

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))


redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)


# ============================================================
# CACHE KEY
# ============================================================

def generate_cache_key(resume_text: str) -> str:
    """
    Generate a unique SHA-256 cache key for the resume text.
    """

    return "resume:" + hashlib.sha256(
        resume_text.encode("utf-8")
    ).hexdigest()


# ============================================================
# GET CACHED RESULT
# ============================================================

def get_cached_result(resume_text: str):
    """
    Retrieve a previously cached extraction result.
    """

    key = generate_cache_key(resume_text)

    cached_result = redis_client.get(key)

    if cached_result:
        return json.loads(cached_result)

    return None


# ============================================================
# SET CACHED RESULT
# ============================================================

def set_cached_result(
    resume_text: str,
    result: dict,
    expiration: int = 3600
):
    """
    Store the extraction result in Redis.

    Default expiration:
    3600 seconds = 1 hour
    """

    key = generate_cache_key(resume_text)

    redis_client.setex(
        key,
        expiration,
        json.dumps(result)
    )