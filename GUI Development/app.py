from flask import Flask, request, render_template, jsonify
import joblib
import re
import nltk
import os
from nltk.corpus import stopwords

# --- Initialize Flask app ---
app = Flask(__name__)

# --- Paths to model files ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "../Model Training and Testing")

# --- Download and load stopwords ---
try:
    stop_words = set(stopwords.words('english'))
except LookupError:
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))

# --- Load saved model & vectorizer ---
print("Loading model and vectorizer...")
vectorizer = joblib.load(os.path.join(MODEL_DIR, 'tfidf_vectorizer.pkl'))
model = joblib.load(os.path.join(MODEL_DIR, 'naive_bayes_model.pkl'))
print("Model and vectorizer loaded successfully!")

# --- Preprocess function ---
def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = text.lower()
    text = ' '.join(word for word in text.split() if word not in stop_words)
    return text

# --- Route to serve the HTML page ---
@app.route("/")
def index():
    return render_template("index.html")

# --- Route to handle predictions ---
@app.route("/predict", methods=["POST"])
def predict():
    try:
        user_input = request.form.get("user_input", "").strip()
        if not user_input:
            return jsonify({"error": "No input provided"}), 400

        print(f"Received input: {user_input}")
        cleaned_input = clean_text(user_input)
        print(f"Cleaned input: {cleaned_input}")

        X_test_tfidf = vectorizer.transform([cleaned_input])
        prediction = model.predict(X_test_tfidf)[0]
        print(f"Prediction: {prediction}")

        sentiment = "Positive" if prediction == 2 else "Negative"
        return jsonify({"sentiment": sentiment})

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5001)
