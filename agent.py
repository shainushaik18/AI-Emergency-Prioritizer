import re
import joblib
from scipy.sparse import hstack


# Load trained files
model = joblib.load("svm_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")
encoder = joblib.load("department_encoder.pkl")


# Text cleaning function
def clean_text(text):
    text = str(text).lower()

    # Remove URLs
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)

    # Remove special characters and numbers
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# Predict complaint urgency
def predict_complaint(complaint_text, department):

    # Clean complaint
    cleaned_text = clean_text(complaint_text)

    # Convert complaint text into TF-IDF
    text_features = tfidf.transform([cleaned_text])

    # Encode department
    department_features = encoder.transform(
        [[department.lower().strip()]]
    )

    # Combine text + department features
    final_features = hstack([
        text_features,
        department_features
    ])

    # Predict urgency
    prediction = model.predict(final_features)

    return prediction[0]