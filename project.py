import pandas as pd
import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# -------------------------------
# DOWNLOAD NLTK DATA
# -------------------------------
nltk.download('punkt')
nltk.download('stopwords')

# -------------------------------
# STEP 1: LOAD MULTIPLE DATASETS
# -------------------------------
files = ["sarcastic.txt", "normal.txt", "positive.txt", "negative.txt"]

sentences = []
labels = []

for filename in files:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            if "\t" in line:
                parts = line.split("\t")
            else:
                parts = line.rsplit(" ", 1)

            if len(parts) == 2:
                sentence = parts[0].strip()
                label = parts[1].strip()

                if label in ["0", "1"]:
                    sentences.append(sentence)
                    labels.append(int(label))

# Create DataFrame
data = pd.DataFrame({"text": sentences, "label": labels})

print("Total rows loaded:", len(data))

# -------------------------------
# STEP 2: PREPROCESSING
# -------------------------------
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z]', ' ', text)

    words = word_tokenize(text)
    words = [w for w in words if w not in stop_words and len(w) > 2]

    return " ".join(words) if words else text

data['cleaned'] = data['text'].apply(preprocess)

# Remove empty rows
data = data[data['cleaned'].apply(lambda x: x.strip() != "")]

# -------------------------------
# STEP 3: FEATURE EXTRACTION
# -------------------------------
vectorizer = TfidfVectorizer(
    max_features=7000,
    ngram_range=(1,2),
    min_df=2
)

X = vectorizer.fit_transform(data['cleaned'])
y = data['label']

# -------------------------------
# STEP 4: TRAIN TEST SPLIT
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# STEP 5: TRAIN MODEL
# -------------------------------
model = LogisticRegression(
    max_iter=300,
    class_weight='balanced'
)

model.fit(X_train, y_train)

# -------------------------------
# STEP 6: EVALUATION
# -------------------------------
y_pred = model.predict(X_test)
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))

# -------------------------------
# STEP 7: SMART PREDICTION
# -------------------------------
def predict_sarcasm(text):
    text_lower = text.lower()

    # Rule-based safety
    simple_patterns = ["my name is", "i am", "this is", "we are", "they are"]
    for pattern in simple_patterns:
        if pattern in text_lower:
            return "Not Sarcastic"

    cleaned = preprocess(text)
    vector = vectorizer.transform([cleaned])

    prob = model.predict_proba(vector)[0]

    return "Sarcastic" if prob[1] > 0.7 else "Not Sarcastic"

# -------------------------------
# STEP 8: USER INPUT
# -------------------------------
print("\nEnter a sentence (type 'exit' to stop):")

while True:
    user_input = input(">> ")

    if user_input.lower() == "exit":
        break

    print("Prediction:", predict_sarcasm(user_input))