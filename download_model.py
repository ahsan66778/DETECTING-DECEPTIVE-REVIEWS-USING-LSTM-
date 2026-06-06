from transformers import AutoTokenizer, AutoModelForSequenceClassification
import os

# Model save karne ki jagah
SAVE_PATH = "./models/fake_review_model"

print("=" * 55)
print("   TruthReviewAI - MODEL DOWNLOADER")
print("=" * 55)
print()
print("Model download ho raha hai Hugging Face se...")
print("(Pehli baar ~250MB download hoga, wait karo)")
print()

# Yeh model fake/real text classify karne ke liye best hai
MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"

try:
    # Tokenizer download karo
    print("[ 1/2 ] Tokenizer download ho raha hai...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    print("        Tokenizer done ✓")
    print()

    # Model download karo
    print("[ 2/2 ] Model download ho raha hai...")
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
    print("        Model done ✓")
    print()

    # Local folder mein save karo
    print("Model local folder mein save ho raha hai...")
    os.makedirs(SAVE_PATH, exist_ok=True)
    tokenizer.save_pretrained(SAVE_PATH)
    model.save_pretrained(SAVE_PATH)

    print()
    print("=" * 55)
    print("  ✅ MODEL SUCCESSFULLY DOWNLOAD HO GAYA!")
    print(f"  📁 Saved at: {SAVE_PATH}")
    print("=" * 55)
    print()
    print("Ab tum  -->  python test_reviews.py  chala sakte ho")

except Exception as e:
    print()
    print("=" * 55)
    print("  ❌ ERROR AAYA:")
    print(f"  {e}")
    print("=" * 55)
    print()
    print("Fix karo:")
    print("  1. Internet check karo")
    print("  2. Yeh command chalao:")
    print("     pip install transformers torch")
