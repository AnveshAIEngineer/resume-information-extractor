import redis
import json
import hashlib


redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def generate_cache_key(resume_text: str) -> str:
    return "resume:" + hashlib.sha256(
        resume_text.encode("utf-8")
    ).hexdigest()


def get_cached_result(resume_text: str):
    key = generate_cache_key(resume_text)

    cached_result = redis_client.get(key)

    if cached_result:
        return json.loads(cached_result)

    return None


def set_cached_result(resume_text: str, result: dict, expiration: int = 3600):
    key = generate_cache_key(resume_text)

    redis_client.setex(
        key,
        expiration,
        json.dumps(result)
    )

if __name__ == "__main__":

    test_resume = "John Doe Python Developer 2.5 years experience"

    test_result = {
        "name": "John Doe",
        "email": "john.doe@gmail.com",
        "phone": "not_available",
        "skills": ["Python", "SQL"],
        "total_experience_years": 2.5
    }

    set_cached_result(test_resume, test_result)

    cached_result = get_cached_result(test_resume)

    print("Cached result:")
    print(cached_result)