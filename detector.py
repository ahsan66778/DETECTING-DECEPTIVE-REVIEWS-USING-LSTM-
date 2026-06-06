import re
from collections import Counter
import torch
from config import FAKE_THRESHOLD, SST2_CONF_TIP, MAX_TOKENS

def clean_text(text):
    """Normalize text: lowercase and remove non-alphabetic characters."""
    t = str(text).lower()
    t = re.sub(r'[^a-z\s]', '', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

def get_sst2_score(text, tokenizer, bert_model):
    """Extract sentiment strength using DistilBERT SST-2."""
    inputs = tokenizer(
        text,
        return_tensors='pt',
        truncation=True,
        padding=True,
        max_length=MAX_TOKENS
    )
    inputs = {k: v.to('cpu') for k, v in inputs.items()}
    with torch.no_grad():
        outputs = bert_model(**inputs)

    probs = torch.softmax(outputs.logits, dim=1)[0]
    label_map = bert_model.config.id2label 
    pred_idx = torch.argmax(probs).item()
    is_pos = (label_map[pred_idx] == 'POSITIVE')
    return is_pos, probs[pred_idx].item()

def rule_based_score(text, rating):
    """
    Calculate a fake review score based on linguistic heuristics.
    Returns: (score, list of detected signals)
    """
    score = 0.0
    signals = []
    words = text.split()
    n_words = max(len(words), 1)

    # Signal 1: Caps Ratio
    alpha_chars = [c for c in text if c.isalpha()]
    caps_ratio = sum(1 for c in alpha_chars if c.isupper()) / max(len(alpha_chars), 1)
    if caps_ratio > 0.6:
        score += 0.30
        signals.append(f"Excessive CAPS ({caps_ratio:.0%} uppercase)")
    elif caps_ratio > 0.35:
        score += 0.12
        signals.append(f"High CAPS ({caps_ratio:.0%} uppercase)")

    # Signal 2: Exclamation marks
    excl = text.count('!')
    if excl >= 5:
        score += 0.25
        signals.append(f"Excessive punctuation ('!' found {excl} times)")
    elif excl >= 3:
        score += 0.10
        signals.append(f"Multiple exclamation marks")

    # Signal 3: Repeated words (spam detection)
    wfreq = Counter(re.findall(r'\b\w+\b', text.lower()))
    stop = {'the','a','an','is','it','this','and','or','to','of','my','i','was','are','in','for','with'}
    wfreq = {w:c for w,c in wfreq.items() if w not in stop and len(w) > 2}
    if wfreq:
        top_word, top_count = max(wfreq.items(), key=lambda x: x[1])
        if top_count >= 3 and top_count / n_words > 0.10:
            score += 0.20
            signals.append(f"Spam pattern: '{top_word}' repeated {top_count}x")

    # Signal 4: Known spam phrases
    spam_phrases = [
        'best ever', 'worst ever', 'ever made', 'in history',
        'changed my life', 'must buy', 'do not buy',
        'scam scam', 'fraud fraud', 'avoid avoid',
        'terrible terrible', 'amazing amazing',
        'zero stars', 'life changing', 'game changer',
        'best purchase', 'must have', 'highly highly'
    ]
    found = [p for p in spam_phrases if p in text.lower()]
    if found:
        score += min(len(found) * 0.12, 0.28)
        signals.append(f"Spam phrases detected: {', '.join(found[:2])}")

    # Signal 5: Review Length
    if n_words <= 4:
        score += 0.15
        signals.append("Suspiciously short review")

    # Signal 6: Rating vs Content Mismatch
    neg_words = ['worst','terrible','awful','scam','fraud','garbage','useless','avoid','broken','fake','horrible']
    pos_words = ['amazing','excellent','love','best','perfect','great','wonderful','fantastic','outstanding']
    
    if rating >= 4 and any(w in text.lower() for w in neg_words):
        score += 0.20
        signals.append(f"Rating ({rating}★) mismatch with negative tone")
    if rating <= 2 and any(w in text.lower() for w in pos_words):
        score += 0.20
        signals.append(f"Rating ({rating}★) mismatch with positive tone")

    # Signal 7: Repeated punctuation
    if len(re.findall(r'[!?]{2,}', text)) >= 3:
        score += 0.15
        signals.append("Excessive repeated punctuation")

    return min(score, 1.0), signals

def get_nb_sentiment(text, sent_model, tfidf):
    """Predict sentiment using Naive Bayes + TF-IDF."""
    clean = clean_text(text)
    vec = tfidf.transform([clean])
    pred = sent_model.predict(vec)[0]
    conf = sent_model.predict_proba(vec)[0].max() * 100
    return (pred == 1), conf

def predict(review_text, rating, tokenizer, bert_model, sent_model, tfidf):
    """
    Hybrid analysis combining Deep Learning, Rule-Based heuristics, and Classical ML.
    """
    # 1. SST-2 sentiment signal for borderline cases
    sst2_pos, sst2_conf = get_sst2_score(review_text, tokenizer, bert_model)

    # 2. Heuristic-based fake score
    rule_score, signals = rule_based_score(review_text, rating)

    # 3. Final sentiment classification
    nb_pos, nb_conf = get_nb_sentiment(review_text, sent_model, tfidf)

    # Final Decision Logic
    is_fake = rule_score >= FAKE_THRESHOLD
    fake_conf = rule_score * 100

    # Borderline heuristic: Short overly-positive 5-star reviews
    if not is_fake and 0.20 <= rule_score < FAKE_THRESHOLD:
        words = len(review_text.split())
        if sst2_pos and sst2_conf > SST2_CONF_TIP and rating == 5 and words <= 15:
            is_fake = True
            fake_conf = 60.0
            signals.append("Borderline: High-confidence positive short review")

    return {
        "is_fake": is_fake,
        "fake_conf": fake_conf,
        "real_conf": 100.0 - fake_conf,
        "is_pos": nb_pos,
        "sent_conf": nb_conf,
        "signals": signals,
        "sst2_pos": sst2_pos,
        "sst2_conf": sst2_conf,
        "rule_score": rule_score,
    }
