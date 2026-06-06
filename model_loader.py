# ================================================
# MODEL LOADER — Load all ML models
# ================================================

import streamlit as st
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import joblib
from config import MODEL_DIR, SENTIMENT_MODEL_PATH, TFIDF_PATH


@st.cache_resource
def load_models():
    """
    Teeno models load karta hai:
      1. DistilBERT SST-2 tokenizer + model  (fake_review_model/)
      2. Naive Bayes sentiment model          (best_sentiment_model.pkl)
      3. TF-IDF vectorizer                    (tfidf_vectorizer.pkl)

    Returns: (tokenizer, bert_model, sent_model, tfidf)
    """
    try:
        tokenizer  = AutoTokenizer.from_pretrained(MODEL_DIR)
        bert_model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
        bert_model.to('cpu')
        bert_model.eval()

        sent_model = joblib.load(SENTIMENT_MODEL_PATH)
        tfidf      = joblib.load(TFIDF_PATH)

        return tokenizer, bert_model, sent_model, tfidf

    except Exception as e:
        st.error(f"❌ Model Load Error: {e}")
        st.info(
            "Pehle 'python download_model.py' chalao aur check karo ke "
            "models/ folder mein best_sentiment_model.pkl aur "
            "tfidf_vectorizer.pkl files exist karti hain."
        )
        st.stop()
