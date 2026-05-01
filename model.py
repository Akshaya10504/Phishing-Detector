from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import re

# Training dataset

emails = [

# phishing emails
"verify your bank account immediately",
"reset your password now",
"urgent action required login to your account",
"click this link to update your bank details",
"your account will be suspended verify now",
"confirm your password to continue",
"update payment information immediately",

# safe emails
"team meeting tomorrow morning",
"project deadline reminder",
"lunch meeting scheduled for friday",
"please review the attached report",
"call me when you are free",
"assignment submission deadline extended",
"lets schedule a project discussion"

]

labels = [
1,1,1,1,1,1,1,   # phishing
0,0,0,0,0,0,0    # safe
]

# TF-IDF vectorizer

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(emails)

# Logistic Regression model

model = LogisticRegression()

model.fit(X, labels)

# Suspicious phishing keywords

suspicious_words = [
"verify",
"password",
"urgent",
"bank",
"account",
"login",
"click",
"confirm",
"update",
"payment"
]

# Email analysis function

def analyze_email(text):

    # Convert email text to vector
    text_vector = vectorizer.transform([text])

    # Predict class
    prediction = model.predict(text_vector)[0]

    # Predict phishing probability
    probability = model.predict_proba(text_vector)[0][1]

    risk_score = int(probability * 100)

    # Detect suspicious keywords

    detected_words = []

    for word in suspicious_words:
        if word in text.lower():
            detected_words.append(word)

    # Detect URLs

    urls = re.findall(r'https?://\S+', text)

    return prediction, risk_score, detected_words, urls