---
id: "1907280876343534032"
author: "Romee Panchal"
username: "@romitheguru"
scraped_date: 2026-06-06
url: "https://x.com/romitheguru/status/1907280876343534032"
tags: [twitter, bookmark]
---

# Tweet by Romee Panchal (@romitheguru)

Here are five challenging projects to help you learn and practice LSTM networks:

1. Character-Level Language Model (Next-Character Prediction)

Challenge:
Train an LSTM to generate text character-by-character in the style of a given corpus (e.g., Shakespeare, tweets, code snippets).
Steps:
Use a dataset of text (e.g., Shakespeare’s plays).

Tokenize the text at the character level.
Train an LSTM to predict the next character given a sequence of previous characters.
Generate text by sampling predictions.
Difficulty Level: Medium
 Concepts Practiced: Sequence modeling, temperature-based sampling, vanishing gradients.
2. Time Series Anomaly Detection (Fraudulent Behavior in Mobile Sessions)

Challenge:
Use an LSTM autoencoder to detect anomalies in time series data (e.g., fraudulent Swiggy app sessions based on timestamped events).
Steps:

Use sequential mobile session data from android_session_insight_flt.

Train an LSTM autoencoder to reconstruct normal session behaviors.
Identify anomalies as high-reconstruction error events.
Tune thresholds to minimize false positives.

Difficulty Level: High
 Concepts Practiced: Anomaly detection, autoencoders, reconstruction loss.
3. Device Fingerprint Evolution Tracking
Challenge:
Model changes in mobile device attributes (e.g., IP, GPS, fingerprint) over time and predict if a device is being spoofed.
Steps:
Convert device session history into a sequence of changes over time.

Train an LSTM to predict the next set of device attributes.
Use prediction deviations to flag possible spoofing attempts.

Difficulty Level: High
 Concepts Practiced: Sequential anomaly detection, adversarial examples in ML.

4. Multi-Modal Location Consistency Check
Challenge:
Use LSTM to learn patterns between iplocation_city, gpslocation_city, and network_city to flag potential GPS spoofing.
Steps:

Format location changes as sequences (e.g., IP-to-GPS transitions).
Train an LSTM to learn normal sequences of transitions.
Identify inconsistencies when the predicted next location does not match observed data.
Difficulty Level: High
 Concepts Practiced: Multi-modal learning, location fraud detection.

5. Fraudulent Order Sequence Detection
Challenge:
Detect fraudulent orders on Swiggy by analyzing order patterns using LSTMs.

Steps:

Convert user order history into a sequential format.
Train an LSTM to predict normal user behavior.
Detect sequences that deviate significantly from normal patterns (e.g., multiple users ordering from the same device with slight variations).

Difficulty Level: High
 Concepts Practiced: Behavioral sequence modeling, fraud detection.

Prompt:
Give me {X} challenging problems to help me learn and practice {TOPIC} in {SUBJECT}.

[View on X](https://x.com/romitheguru/status/1907280876343534032) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fromitheguru%2Fstatus%2F1907280876343534032)
