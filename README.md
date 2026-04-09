# Phishing Message Detection Prototype

## Overview
Phishing attacks remain one of the most common and damaging forms of cyber fraud, 
often targeting vulnerable populations through urgency, impersonation, and deceptive 
messaging. This project is a lightweight prototype designed to identify potential 
phishing messages using rule-based detection of linguistic and behavioral patterns.

## Objective
Explore how simple feature based techniques can serve as an initial step toward 
detecting phishing attempts in text-based communication.

## Approach
This prototype uses a rule-based classification system that analyzes messages across 
several signal categories:

- **Core phishing indicators** - "urgent", "bank", "password", "account suspended"
- **Scam / social engineering signals** - "won", "gift card", "congratulations"
- **Call-to-action phrases** - "click here", "verify now", "claim now"
- **Technical indicators** - presence of URLs, excessive punctuation
- **Behavioral cues** - requests for confirmation or immediate action

### Scoring Logic
Each feature category contributes a weighted score. Strong signals (
account-related phishing keywords) contribute +2; moderate signals (scam 
keywords, calls to action) contribute +1. High-risk feature combinations - such as 
"bank" co-occurring with "suspended" - receive an additional boost. Scores are 
capped at 5 to maintain interpretability.

### Classification Thresholds
| Score | Classification |
|-------|---------------|
| 0–1 | Low Risk / Likely Safe |
| 2–3 | Moderate Risk |
| 4–5 | High Risk Phishing |

## Example Output
<img width="766" height="434" alt="Image" src="https://github.com/user-attachments/assets/fb6f89f1-9a89-4bb0-9e7d-5e3f08e326f5" />

## Iteration Log
| Version | Change |
|---------|--------|
| v1 | Basic keyword matching |
| v2 | Added scam detection and call-to-action signals |
| v2.1 | Introduced weighted scoring |
| v2.2 | Removed duplicate signal counting |
| v2.3 | Added feature grouping and interaction-based boosts |

## Limitations
- Rule-based system, not machine learning-based
- Limited dataset and manual feature selection
- Cannot capture deeper semantic meaning or context
- May miss subtle or novel phishing strategies

## Future Directions
- Train a supervised ML model on labeled phishing datasets
- Apply NLP techniques for semantic understanding
- Incorporate metadata (sender domain, email headers)
- Evaluate with precision/recall metrics

## Why This Matters
Phishing attacks exploit trust, urgency, and human behavior disproportionately 
harming vulnerable populations such as seniors. This project is an initial step 
toward understanding how these patterns can be detected and mitigated 
computationally.

## Author
Berthonise Charles
