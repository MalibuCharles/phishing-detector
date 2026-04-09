import re
import pandas as pd

PHISHING_KEYWORDS = [
    "urgent", "immediate action", "verify your account",
    "password", "bank", "ssn", "login",
    "suspended", "refund", "payment required"
]

SCAM_KEYWORDS = [
    "won", "winner", "gift card",
    "congratulations", "selected",
    "exclusive", "reward"
]

CALL_TO_ACTION = [
    "click here", "verify now",
    "claim now", "login here"
]


def detect_phishing(message):
    score = 0
    message_lower = message.lower()

    # Feature flags
    has_phishing = any(keyword in message_lower for keyword in PHISHING_KEYWORDS)
    has_scam = any(keyword in message_lower for keyword in SCAM_KEYWORDS)
    has_cta = any(phrase in message_lower for phrase in CALL_TO_ACTION)
    has_link = bool(re.search(r"http[s]?://", message))
    has_urgency = message.count("!") > 1
    has_confirm = "confirm" in message_lower

    # High-risk
    is_account_takeover = ("bank" in message_lower and "suspended" in message_lower)

    # Base scoring
    if has_phishing:
        score += 2

    if has_scam:
        score += 1

    if has_cta:
        score += 1

    if has_link:
        score += 1

    if has_urgency:
        score += 1

    if has_confirm:
        score += 1

    # Boost for critical phishing pattern
    if is_account_takeover:
        score += 1

    # Cap score: 5
    return min(score, 5)


def classify_message(score):
    if score >= 4:
        return "High Risk Phishing"
    elif score >= 2:
        return "Moderate Risk"
    else:
        return "Low Risk / Likely Safe"


def run_demo():
    data = pd.read_csv("sample_data.csv")

    print("\nPhishing Detection Results (v2.3):\n")

    for index, row in data.iterrows():
        message = row["message"]
        score = detect_phishing(message)
        label = classify_message(score)

        print(f"Message: {message}")
        print(f"Score: {score} → {label}")
        print("-" * 50)


if __name__ == "__main__":
    run_demo()