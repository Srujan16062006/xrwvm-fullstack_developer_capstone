import requests, os
from dotenv import load_dotenv
load_dotenv()
backend_url = os.getenv("backend_url", default="http://localhost:3030")
sentiment_analyzer_url = os.getenv("sentiment_analyzer_url", default="http://localhost:5050/")
def get_request(endpoint, **kwargs):
    params = "".join(f"{k}={v}&" for k, v in kwargs.items())
    try:
        return requests.get(f"{backend_url}{endpoint}?{params}").json()
    except:
        return []
def analyze_review_sentiments(text):
    try:
        return requests.get(f"{sentiment_analyzer_url}analyze/{text}").json()
    except:
        return {"sentiment": "neutral"}
def post_review(data_dict):
    try:
        return requests.post(f"{backend_url}/insert_review", json=data_dict).json()
    except:
        return {"status": 500}
