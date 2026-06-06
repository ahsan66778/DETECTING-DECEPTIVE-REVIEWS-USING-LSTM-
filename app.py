import streamlit as st
import time
import warnings
import logging
from styles import get_css
from components import (
    navbar_html, hero_html, result_cards_html,
    verdict_banner_html, review_display_html,
    how_it_works_html, tech_stack_html, footer_html
)
from model_loader import load_models
from detector import predict

# Suppress warnings and logs
warnings.filterwarnings("ignore")
logging.getLogger("transformers").setLevel(logging.ERROR)

st.set_page_config(
    page_title="TruthReviewAI — Detecting Deceptive Reviews",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load UI and Models
st.markdown(get_css(), unsafe_allow_html=True)
st.markdown(navbar_html(), unsafe_allow_html=True)
tokenizer, bert_model, sent_model, tfidf = load_models()

st.markdown('<div class="main-wrap">', unsafe_allow_html=True)
st.markdown(hero_html(), unsafe_allow_html=True)

# Input Section
# Input Section
st.markdown('<div class="sec-label">✍️ &nbsp;Review Input</div>', unsafe_allow_html=True)

review = st.text_area(
    "review_input",
    height=145,
    placeholder="Paste or type a product review here to analyse...",
    label_visibility="collapsed"
)

col_s, col_r, col_btn = st.columns([2.5, 1, 1.5], gap="medium")
with col_s:
    rating = st.slider("⭐  Star Rating", min_value=1, max_value=5, value=5)
with col_r:
    st.markdown(
        f'<div style="margin-top:2.2rem;font-size:0.85rem;color:#64748b;white-space:nowrap;">'
        f'{"⭐"*rating} ({rating}/5)</div>',
        unsafe_allow_html=True
    )
with col_btn:
    st.markdown('<div style="margin-top:1.6rem;">', unsafe_allow_html=True)
    clicked = st.button("🔍  Analyse Review", type="primary", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Analysis Results
if clicked:
    if not review.strip():
        st.warning("⚠️  Please enter a review first.")
    elif len(review.split()) < 3:
        st.warning("⚠️  Review too short — please enter at least 3 words.")
    else:
        with st.spinner("🤖  Analysing review..."):
            time.sleep(0.3)
            r = predict(review, rating, tokenizer, bert_model, sent_model, tfidf)

        st.markdown("---")
        st.markdown('<div class="sec-label">📊 &nbsp;Analysis Results</div>', unsafe_allow_html=True)
        st.markdown(result_cards_html(r, rating), unsafe_allow_html=True)
        st.markdown(verdict_banner_html(r["is_fake"], r["is_pos"]), unsafe_allow_html=True)
        
        st.markdown('<div class="sec-label">📝 &nbsp;Analysed Review</div>', unsafe_allow_html=True)
        st.markdown(review_display_html(review, rating), unsafe_allow_html=True)

# Information Sections
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="sec-label">⚙️ &nbsp;How It Works</div>', unsafe_allow_html=True)
st.markdown(how_it_works_html(), unsafe_allow_html=True)

st.markdown('<div class="sec-label">🛠️ &nbsp;Technology Stack</div>', unsafe_allow_html=True)
st.markdown(tech_stack_html(), unsafe_allow_html=True)

st.markdown(footer_html(), unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)