import pandas as pd
import nltk
from bs4 import BeautifulSoup
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import joblib
import os
os.makedirs("model_weights", exist_ok=True)
# Load NLTK data
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

def clean_text(text):
    """
    Comprehensive text cleaning function for NLP preprocessing.
    """
    if isinstance(text, str):
        # Convert to lowercase
        text = text.lower()
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        # Tokenize
        tokens = word_tokenize(text)
        # Remove stopwords
        stop_words = set(stopwords.words('english')).union(set(stopwords.words('french')))
        tokens = [token for token in tokens if token not in stop_words]
        # Lemmatize
        lemmatizer = WordNetLemmatizer()
        tokens = [lemmatizer.lemmatize(token) for token in tokens]
        # Join tokens back and clean extra whitespace
        return ' '.join(tokens).strip()
    return text

print("Loading articles...")
Articles = pd.read_csv('data/Articles_clustered.csv')

print("Processing text data...")
Articles['combined'] = (Articles['title'] + ' ' + 
                     Articles['abstract'] + ' ' + 
                     Articles['author keywords'] + ' ' + 
                     Articles['journal_name'])

print("Cleaning text...")
Articles['combined'] = Articles['combined'].apply(clean_text)

print("Creating TF-IDF vectors...")
tfidf = TfidfVectorizer(max_features=1000)
X = tfidf.fit_transform(Articles['combined'])

print("Applying K-Means clustering...")
best_k = 6
kmeans = KMeans(n_clusters=best_k, init='k-means++', random_state=42)
Articles['cluster'] = kmeans.fit_predict(X)

print("Saving models...")
joblib.dump(tfidf, 'model_weights/tfidf.pkl')
joblib.dump(kmeans, 'model_weights/kmeans_model.pkl')

print("Models saved successfully!")