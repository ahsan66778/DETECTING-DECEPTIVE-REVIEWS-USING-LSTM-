def navbar_html():
    return """
<div class="topnav">
    <div class="nav-brand">🔬 TruthReviewAI</div>
    <div class="nav-pill">Detecting Deceptive Reviews</div>
    <div class="nav-right">
        <div class="nav-dot"></div>
        <span>Models Active</span>
    </div>
</div>
"""

def hero_html():
    return """
<div class="hero">
    <div style="position:relative;z-index:2;">
        <div class="htitle">TRUTH<br>REVIEW AI</div>
        <div class="hsub">
            Hybrid engine combining linguistic heuristics, 
            DistilBERT transformers, and Naive Bayes analysis.
        </div>
        <div class="hstats">
            <div><div class="hstat-val">HYBRID</div><div class="hstat-lbl">Engine</div></div>
            <div><div class="hstat-val">95.6%</div><div class="hstat-lbl">Sentiment</div></div>
            <div><div class="hstat-val">7</div><div class="hstat-lbl">Signals</div></div>
        </div>
    </div>
    <div class="mini-cards">
        <div class="mc">
            <div class="mc-icon b">🔎</div>
            <div class="mc-info">
                <div class="mc-title">Linguistic Analysis</div>
                <div class="mc-desc">CAPS · Punctuation · Spam Phrases</div>
            </div>
            <span class="mc-badge g">ACTIVE</span>
        </div>
        <div class="mc">
            <div class="mc-icon g">🤖</div>
            <div class="mc-info">
                <div class="mc-title">Deep Learning (SST-2)</div>
                <div class="mc-desc">Transformer sentiment strength</div>
            </div>
            <span class="mc-badge g">ACTIVE</span>
        </div>
        <div class="mc">
            <div class="mc-icon a">📊</div>
            <div class="mc-info">
                <div class="mc-title">Classical ML</div>
                <div class="mc-desc">Naive Bayes · TF-IDF</div>
            </div>
            <span class="mc-badge g">ACTIVE</span>
        </div>
    </div>
</div>
"""

def result_cards_html(result, rating):
    is_fake = result["is_fake"]
    fcolor = "r" if is_fake else "g"
    ficon = "🚨" if is_fake else "✅"
    fverdict = "DECEPTIVE REVIEW" if is_fake else "TRUTHFUL REVIEW"
    fconf = result["fake_conf"] if is_fake else result["real_conf"]
    
    is_pos = result["is_pos"]
    scolor = "g" if is_pos else "r"
    sicon = "😊" if is_pos else "😞"
    sverdict = "POSITIVE SENTIMENT" if is_pos else "NEGATIVE SENTIMENT"

    sig_rows = ""
    if result["signals"]:
        for s in result["signals"][:5]:
            sig_rows += f'<div class="signal-row"><span class="signal-name">⚠ {s}</span><span class="sig-fake">Flagged</span></div>'
    else:
        sig_rows = '<div class="signal-row"><span class="signal-name">✓ No suspicious patterns</span><span class="sig-real">Clean</span></div>'

    stars_str = "⭐" * rating
    detail_rows = f"""
    <div class="signal-row"><span class="signal-name">DistilBERT Score</span><span class="{'sig-real' if result['sst2_pos'] else 'sig-fake'}">{result['sst2_conf']:.0%}</span></div>
    <div class="signal-row"><span class="signal-name">Naive Bayes</span><span class="{'sig-real' if is_pos else 'sig-fake'}">{result['sent_conf']:.1f}%</span></div>
    <div class="signal-row"><span class="signal-name">User Rating</span><span class="sig-amber">{stars_str}</span></div>
    """

    return f"""
<div class="res-grid">
    <div class="rc {'fake' if is_fake else 'real'}">
        <div class="rc-head">
            <div class="rc-icon {fcolor}">{ficon}</div>
            <div><div class="rc-type">🕵️ Detection Result</div><span class="rc-tag">Rule + DL Hybrid</span></div>
        </div>
        <div class="rc-verdict {fcolor}">{fverdict}</div>
        <div class="bar-track"><div class="bar-fill {fcolor}" style="width:{fconf:.1f}%"></div></div>
        <div class="bar-row"><span class="bar-lbl">Confidence</span><span class="bar-val">{fconf:.1f}%</span></div>
        <div class="signal-box">{sig_rows}</div>
    </div>
    <div class="rc {'pos' if is_pos else 'neg'}">
        <div class="rc-head">
            <div class="rc-icon {scolor}">{sicon}</div>
            <div><div class="rc-type">💬 Tone Analysis</div><span class="rc-tag">Naive Bayes</span></div>
        </div>
        <div class="rc-verdict {scolor}">{sverdict}</div>
        <div class="bar-track"><div class="bar-fill {scolor}" style="width:{result['sent_conf']:.1f}%"></div></div>
        <div class="bar-row"><span class="bar-lbl">Confidence</span><span class="bar-val">{result['sent_conf']:.1f}%</span></div>
        <div class="signal-box">{detail_rows}</div>
    </div>
</div>
"""

def verdict_banner_html(is_fake, is_pos):
    if is_fake and is_pos:
        vt, vc, vbg, vi = "Likely a <strong>fake positive</strong> review — possibly sponsored or bot-generated.", "#FBBF24", "rgba(251,191,36,0.08)", "⚠️"
    elif is_fake and not is_pos:
        vt, vc, vbg, vi = "Likely a <strong>fake negative</strong> review — possibly a competitor attack.", "#F87171", "rgba(248,113,113,0.08)", "🚩"
    elif not is_fake and is_pos:
        vt, vc, vbg, vi = "Appears to be a <strong>genuine positive</strong> review.", "#34D399", "rgba(52,211,153,0.08)", "✅"
    else:
        vt, vc, vbg, vi = "Appears to be a <strong>genuine negative</strong> review.", "#4F8EF7", "rgba(79,142,247,0.08)", "💬"

    return f'<div class="vbanner" style="background:{vbg};border-color:{vc}44;"><div class="vbanner-icon">{vi}</div><div class="vbanner-text" style="color:{vc};">{vt}</div></div>'

def review_display_html(review, rating):
    safe = review.replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')
    return f'<div class="review-display">{safe}<div class="review-meta"><span>{"⭐"*rating} ({rating}/5)</span><span style="opacity:0.4;">·</span><span>{len(review.split())} words</span></div></div>'

def how_it_works_html():
    return """
<div class="how-grid">
    <div class="how-card"><div class="how-num">01</div><div class="how-dot blue">🔎</div><div class="how-title">Rule Check</div><div class="how-desc">Analyses caps, punctuation, spam phrases, and rating mismatch.</div></div>
    <div class="how-card"><div class="how-num">02</div><div class="how-dot cyan">🤖</div><div class="how-title">DistilBERT</div><div class="how-desc">Deep learning model provides sentiment strength signal for borderline cases.</div></div>
    <div class="how-card"><div class="how-num">03</div><div class="how-dot green">📊</div><div class="how-title">Naive Bayes (ML)</div><div class="how-desc">Trained TF-IDF model determines final Positive/Negative sentiment.</div></div>
</div>
"""

def tech_stack_html():
    return """
<div class="tech-wrap">
    <span class="tech-chip">DistilBERT</span><span class="tech-chip">PyTorch</span><span class="tech-chip">Scikit-learn</span>
    <span class="tech-chip">TF-IDF</span><span class="tech-chip">Streamlit</span><span class="tech-chip">Python</span>
</div>
"""

def footer_html():
    return """
<div class="footer">
    <strong>TruthReviewAI</strong> &nbsp;·&nbsp; Detecting Deceptive Reviews<br>
    Muhammad Ahsan Hayat &nbsp;·&nbsp; UAF &nbsp;·&nbsp; 2026
</div>
"""
