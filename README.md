# 🔬 TruthReviewAI — Detecting Deceptive Reviews

**TruthReviewAI** is a professional, hybrid fake review detection system designed to identify deceptive e-commerce reviews using a three-layer analysis engine. It combines linguistic heuristics (Rule-Based), Deep Learning (DistilBERT Transformers), and Classical Machine Learning (Naive Bayes).

---

## 🚀 Quick Start (Running Locally)

Follow these steps to set up the project on your laptop:

### 1. Prerequisites
Ensure you have **Python 3.10+** installed.

### 2. Setup Environment
Open your terminal in the project folder and run:
```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
# Note: For Torch CPU version, run:
# pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

### 4. Download Models
Before running the app, you must download the transformer models:
```bash
python download_model.py
```

### 5. Run the Application
```bash
streamlit run app.py
```

---

## 📂 Project Structure

| File / Folder | Purpose |
| :--- | :--- |
| `app.py` | **Main Entry Point**: Handles the Streamlit UI, user input, and result orchestration. |
| `detector.py` | **Logic Core**: Contains the hybrid detection engine (Rule-Based + BERT + Naive Bayes). |
| `components.py` | **UI Components**: Contains clean HTML/CSS templates for the navigation, hero, and result cards. |
| `styles.py` | **Design System**: Global CSS styling, including the dark theme, responsive grids, and typography. |
| `model_loader.py` | **Resource Manager**: Optimized model loading using Streamlit caching to ensure fast performance. |
| `config.py` | **Global Settings**: Defines paths, thresholds (like `FAKE_THRESHOLD`), and constants. |
| `download_model.py` | **Setup Script**: One-time script to fetch the DistilBERT model from HuggingFace. |
| `models/` | **Storage**: Contains the saved DistilBERT model and the pre-trained Naive Bayes pkl files. |
| `data/` | **Datasets**: Contains the raw CSV files used for initial training and reference. |

---

## 🧠 How It Works (The Hybrid Engine)

TruthReviewAI doesn't rely on just one method. It uses a **Three-Layer Verification** process:

1.  **Layer 1: Rule-Based (Heuristics)**
    *   Scans for "Spam Signals" such as excessive CAPS, repeated punctuation (!!!), spammy phrases ("MUST BUY!"), and mismatch between the star rating and text tone.
2.  **Layer 2: Deep Learning (DistilBERT)**
    *   Uses a Transformer model (`SST-2`) to extract sentiment confidence. This acts as a "tip" signal for borderline cases where linguistic rules might be uncertain.
3.  **Layer 3: Classical ML (Naive Bayes + TF-IDF)**
    *   A custom-trained model specifically for product reviews. It provides the final sentiment verdict (Positive/Negative) with high precision.

---

## 🛠️ Technology Stack

*   **Frontend**: Streamlit (Python-based Web Framework)
*   **Deep Learning**: PyTorch, HuggingFace Transformers (DistilBERT)
*   **Machine Learning**: Scikit-learn (Naive Bayes, TF-IDF)
*   **Data Handling**: Pandas, Regex
*   **Design**: Vanilla CSS3, Google Fonts (Space Grotesk, Bebas Neue)

---

## 👨‍💻 Developed By
**Muhammad Ahsan Hayat**  
University of Agriculture Faisalabad (UAF)  
Final Year Project — 2026

---
*This project is designed for production-level clarity and can be easily extended by adding more detection rules or swapping the transformer models in `config.py`.*
