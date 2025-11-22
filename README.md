# SERVQUAL NLP – Customer Experience Analysis from Google Reviews

Predicting customer experience quality from Google Reviews using NLP, Sentiment Analysis & SERVQUAL Dimension Classification.

This project extracts, cleans, analyzes, and classifies user reviews into Service Quality Dimensions like Reliability, Responsiveness, Assurance, Empathy, and Tangibles, while also performing sentiment prediction and keyword extraction.

---

## 🎯 Project Goals

- Collect Google reviews for multiple service providers
- Clean and preprocess text data
- Perform keyword extraction (RAKE, TF-IDF)
- Analyze sentiment polarity
- Classify reviews into SERVQUAL service dimensions
- Visualize insights (sentiment, service gaps, keywords)
- Train ML models and save outputs

---

## 🧠 Technologies & Methods Used

| Task | Tools / Methods |
|------|----------------|
| Web Scraping | Selenium / Python |
| NLP Preprocessing | NLTK, spaCy, Regex |
| Keyword Extraction | RAKE, TF-IDF |
| Embedding Models | Sentence-BERT (SBERT) |
| ML Classifier | Logistic Regression (One-vs-Rest) |
| Sentiment | VADER / TextBlob |
| Topic Modeling | LDA (Optional) |
| Visualization | Matplotlib / WordCloud / Seaborn |
| Export | sklearn pickle (.pkl) |

---

## 📂 Project Structure

nlp-google-reviews/
│
├── notebooks/ # Jupyter notebooks & experiments
│ ├── scraping.ipynb
│ ├── preprocessing.ipynb
│ ├── keyword_analysis.ipynb
│ ├── sentiment_model.ipynb
│ └── servqual_classifier.ipynb
│
├── data/
│ ├── raw/ # Raw scraped reviews
│ └── processed/ # Cleaned CSV, embeddings
│
├── models/
│ ├── tfidf_vectorizer.pkl
│ ├── sentiment_model.pkl
│ └── servqual_classifier.pkl
│
├── requirements.txt
├── README.md
└── .gitignore

yaml
Copy code

---

## ⚙️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/nlp-google-reviews.git
cd nlp-google-reviews
2. Create a Virtual Environment
bash
Copy code
python -m venv venv
3. Activate Virtual Environment
Windows:
bash
Copy code
venv\Scripts\activate
Mac/Linux:
bash
Copy code
source venv/bin/activate
4. Install Dependencies
bash
Copy code
pip install -r requirements.txt
🚀 How to Run
Preprocessing & Cleaning
bash
Copy code
jupyter notebook notebooks/preprocessing.ipynb
Train Sentiment + SERVQUAL Model
bash
Copy code
jupyter notebook notebooks/servqual_classifier.ipynb
Predict on New Data (example code)
python
Copy code
import pickle
model = pickle.load(open("models/servqual_classifier.pkl", "rb"))
prediction = model.predict(["Very slow response"])
print(prediction)
📊 Output & Visualizations
Top keywords per dimension

Sentiment distribution

Service dimension counts

Model metrics (Accuracy, Precision, Recall, F1)

Word Cloud & LDA topics

📌 Example Insights
Dimension	Insight
Responsiveness	Long waiting time is the major complaint
Empathy	Users appreciate personal support
Reliability	Technical failures decrease trust
Tangibles	Ambience rarely impacts ratings
Assurance	Knowledgeable staff increases positive sentiment

🏆 Future Improvements
Deploy as REST API (FastAPI/Flask)

Live scraping & automated retraining

Multi-lingual support

Deep learning BERT classifier

👨‍💻 Author
Amarnaath P

