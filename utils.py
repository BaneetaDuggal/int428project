
import requests

API_KEY = "your_api_key_here"

def limit_text(text, max_tokens=300):
    return text[:max_tokens * 4]

def fact_check(query):
    query = limit_text(query)

    url = f"https://factchecktools.googleapis.com/v1alpha1/claims:search?query={query}&key={API_KEY}"
    
    try:
        response = requests.get(url)
        data = response.json()

        if "claims" in data:
            return data["claims"][0]["claimReview"][0]["textualRating"]
    except:
        return "API Error"

    return "No fact-check data found"

def analyze_text_quality(text):
    length = len(text)
    words = len(text.split())

    if length < 50:
        return "⚠️ Too short for reliable detection"
    elif words > 300:
        return "✅ Detailed article"
    else:
        return "ℹ️ Moderate length"