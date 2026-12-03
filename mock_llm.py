import time

def ask_llm(prompt):
    """Stand-in for a real LLM API call."""
    time.sleep(0.2)  # pretend we're waiting on the API
    text = prompt.lower()
    if "not" in text:
        return "negative"
    if "love" in text or "great" in text or "good" in text:
        return "positive"
    if "hate" in text or "bad" in text or "awful" in text:
        return "negative"
    return "neutral"