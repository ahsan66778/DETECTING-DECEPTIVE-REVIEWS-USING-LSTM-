# ================================================
# CONFIG — Paths, Constants & Settings
# ================================================

import os

# ─────────────────────────────────────────────
#  BASE DIRECTORY — project root
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ─────────────────────────────────────────────
#  MODEL PATHS
# ─────────────────────────────────────────────
MODEL_DIR            = os.path.join(BASE_DIR, "models", "fake_review_model")
SENTIMENT_MODEL_PATH = os.path.join(BASE_DIR, "models", "best_sentiment_model.pkl")
TFIDF_PATH           = os.path.join(BASE_DIR, "models", "tfidf_vectorizer.pkl")

# ─────────────────────────────────────────────
#  DETECTION SETTINGS
# ─────────────────────────────────────────────
FAKE_THRESHOLD = 0.35     # Rule score >= this = FAKE
SST2_CONF_TIP  = 0.97     # SST-2 confidence for borderline tip
MAX_TOKENS     = 512       # DistilBERT max input tokens
