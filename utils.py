import json
import requests
import os
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

# Load KB
with open("knowledge.json", "r", encoding="utf-8") as f:
    kb = json.load(f)

docs = []

docs.append(kb["company"]["description"])

for plan in kb["plans"]:
    docs.append(
        f'{plan["name"]} costs {plan["price"]}. Features: {", ".join(plan["features"])}'
    )

for policy in kb["policies"]:
    docs.append(policy)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(docs)


def retrieve_context(query):
    q_vec = vectorizer.transform([query])
    scores = cosine_similarity(q_vec, X)[0]
    idx = scores.argsort()[-2:][::-1]

    return "\n".join([docs[i] for i in idx])


# Reliable intent detection (NO API)
def detect_intent(msg):
    msg = msg.lower()

    if any(word in msg for word in ["hi", "hello", "hey"]):
        return "greeting"

    elif any(word in msg for word in [
        "price", "pricing", "cost", "plan", "feature", "refund", "support"
    ]):
        return "pricing"

    elif any(word in msg for word in [
        "buy", "subscribe", "sign up", "interested",
        "want pro", "want basic", "try plan"
    ]):
        return "high_intent"

    return "general"


# API with fallback
def call_llm(prompt):
    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json={"inputs": prompt},
            timeout=20
        )

        if response.status_code != 200:
            return None

        data = response.json()

        if isinstance(data, list):
            return data[0]["generated_text"]

        return None

    except:
        return None


def answer_query(query):
    context = retrieve_context(query)

    prompt = f"""
Answer user using context only.

Context:
{context}

Question:
{query}

Answer:
"""

    result = call_llm(prompt)

    if result:
        return result

    # fallback if API fails
    return context


def mock_lead_capture(name, email, platform):
    print(f"\nLead captured successfully: {name}, {email}, {platform}\n")