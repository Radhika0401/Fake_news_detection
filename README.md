# 📰 Fake News Detection System using NLP and Machine Learning

A complete, production-ready system to detect fake news articles using Natural Language Processing and Machine Learning.

**Project Status:** ✅ Fully Functional | **Python Version:** 3.8+ | **License:** Open Source

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Project Architecture](#project-architecture)
4. [Technology Stack](#technology-stack)
5. [Project Structure](#project-structure)
6. [Installation](#installation)
7. [Usage](#usage)
8. [Dataset](#dataset)
9. [Configuration](#configuration)
10. [Module Documentation](#module-documentation)
11. [How It Works](#how-it-works)
12. [Example Outputs](#example-outputs)
13. [Troubleshooting](#troubleshooting)
14. [Future Enhancements](#future-enhancements)

---

## 🎯 Overview

The **Fake News Detection System** is an AI-powered application that analyzes news articles and predicts whether they are **REAL** or **FAKE** with a confidence score.

The system combines:
- **NLP Techniques** for text preprocessing and feature extraction
- **Machine Learning** classifiers for intelligent prediction
- **Streamlit Interface** for easy interaction

This project is ideal for:
- ✅ BCA Final Year Projects
- ✅ Data Science portfolios
- ✅ NLP learning and experimentation
- ✅ Production-ready fake news detection

---

## ✨ Features

### Core Features
- 📝 **Text Input**: Enter any news headline or full article
- 🤖 **Multiple Models**: Logistic Regression, Naive Bayes, SVM
- 📊 **Confidence Scores**: Get probability of prediction
- 📈 **Model Metrics**: View accuracy, precision, recall, F1-score
- 💾 **Model Persistence**: Save and load trained models
- 🎨 **Web Interface**: Beautiful Streamlit dashboard

### NLP Features
- 🧹 **Text Cleaning**: Removes HTML, URLs, special characters
- 🔤 **Lowercase Conversion**: Normalizes text
- ⛔ **Stopword Removal**: Removes common words
- 🔗 **Lemmatization**: Converts words to base form
- 🏷️ **Tokenization**: Splits text into words

### ML Features
- 🎲 **TF-IDF Vectorization**: Converts text to numerical features
- 📚 **Multiple Classifiers**: Train with different algorithms
- ✂️ **Train-Test Split**: 80-20 split for validation
- 📉 **Performance Analysis**: Detailed metrics and confusion matrix

---

## 🏗️ Project Architecture

### Layered Architecture

```
┌─────────────────────────────────────────┐
│   1. USER INTERFACE LAYER               │
│   (Streamlit Web App)                   │
│   - Input Field                         │
│   - Prediction Display                  │
│   - Model Training Panel                │
│   - Performance Dashboard               │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│   2. DATA INPUT LAYER                   │
│   - CSV Dataset Upload                  │
│   - User Text Input                     │
│   - Data Validation                     │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│   3. TEXT PREPROCESSING LAYER           │
│   (NLP Processing)                      │
│   - Remove URLs/HTML                    │
│   - Lowercase                           │
│   - Remove Punctuation                  │
│   - Tokenization                        │
│   - Stopword Removal                    │
│   - Lemmatization                       │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│   4. FEATURE EXTRACTION LAYER           │
│   - TF-IDF Vectorization                │
│   - Convert text → numerical vectors    │
│   - Max 5000 features                   │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│   5. ML MODEL LAYER                     │
│   - Logistic Regression (Primary)       │
│   - Naive Bayes (Alternative)           │
│   - SVM (Alternative)                   │
│   - Training & Prediction               │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│   6. PREDICTION LAYER                   │
│   - Generate Prediction                 │
│   - Calculate Confidence                │
│   - Return Result                       │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│   7. RESULT OUTPUT LAYER                │
│   - Display Prediction (REAL/FAKE)      │
│   - Show Confidence %                   │
│   - Display Model Metrics               │
└─────────────────────────────────────────┘
```

---

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Python 3.8+ | Core language |
| **NLP** | NLTK | Text preprocessing |
| **ML** | Scikit-learn | Machine learning models |
| **Data** | Pandas, NumPy | Data processing |
| **Vectorization** | TF-IDF | Feature extraction |
| **Frontend** | Streamlit | Web interface |
| **Visualization** | Matplotlib | Charts & graphs |

---

## 📁 Project Structure

```
fake-news-detection/
│
├── dataset/
│   └── fake_news.csv              # Dataset file (add here)
│
├── model/
│   ├── fake_news_model_logistic_regression.pkl
│   ├── fake_news_model_naive_bayes.pkl
│   ├── fake_news_model_svm.pkl
│   ├── vectorizer_logistic_regression.pkl
│   ├── vectorizer_naive_bayes.pkl
│   └── vectorizer_svm.pkl
│
├── preprocessing/
│   └── text_cleaning.py           # Text preprocessing module
│
├── training/
│   └── train_model.py             # Model training module
│
├── app/
│   └── streamlit_app.py           # Main Streamlit app
│
├── requirements.txt               # Python dependencies
│
└── README.md                      # This file
```

---

## 🚀 Installation

### Step 1: Prerequisites

Ensure you have Python 3.8 or higher:
```bash
python --version
```

### Step 2: Clone/Navigate to Project

```bash
cd fake-news-detection
```

### Step 3: Create Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- ✅ streamlit (web framework)
- ✅ pandas & numpy (data processing)
- ✅ nltk (text processing)
- ✅ scikit-learn (machine learning)
- ✅ matplotlib (visualization)

**Installation time:** ~2-3 minutes

---

## 📖 Usage

### Method 1: Quick Start with Sample Data

```bash
streamlit run app/streamlit_app.py
```

This will:
1. Open a web browser at `http://localhost:8501`
2. Load the sample dataset
3. You can immediately start predicting

### Method 2: With Your Own Dataset

1. **Prepare your CSV file** with columns:
   - `text` - The news article content
   - `label` - 0 for REAL, 1 for FAKE

2. **Place in dataset folder**: `dataset/your_dataset.csv`

3. **Run the app**:
   ```bash
   streamlit run app/streamlit_app.py
   ```

4. **Upload dataset** in the "Train Model" page

### Method 3: Command Line Training

```python
# Create a Python script to train the model
from training.train_model import train_and_save_model

# Train model
model = train_and_save_model('dataset/fake_news.csv', model_type='logistic_regression')

# Make predictions
result = model.predict("Your news article here")
print(result)
# Output: {'prediction': 0, 'prediction_text': 'REAL', 'confidence': 0.95}
```

---

## 📊 Dataset

### Expected Format

Your CSV file should have this structure:

```csv
text,label
"Breaking news: Scientists find cure for cancer",0
"Shocking: Billionaire invents time machine",1
"Stock market rises on positive economic data",0
"Government secretly controls minds with 5G",1
```

**CSV Requirements:**
- ✅ Column 1: `text` (article content)
- ✅ Column 2: `label` (0=real, 1=fake)
- ✅ Minimum rows: 100 (recommended: 1000+)
- ✅ Encoding: UTF-8

### Download Real Dataset

**Option 1: Kaggle Fake News Dataset**
```bash
# Install kaggle CLI
pip install kaggle

# Download dataset
kaggle datasets download -d mrisdal/fake-news

# Extract
unzip fake-news.zip

# Place in dataset folder
cp fake_news.csv fake-news-detection/dataset/
```

**Option 2: Use Sample Data**
- The app includes a sample dataset for testing
- Click "Use Sample Data" button in Train Model page

---

## ⚙️ Configuration

### Model Parameters

**In `training/train_model.py`:**

```python
self.vectorizer = TfidfVectorizer(
    max_features=5000,        # Maximum features
    stop_words='english',     # Stopword language
    ngram_range=(1, 2),       # Unigrams and bigrams
    min_df=5,                 # Minimum document frequency
    max_df=0.8                # Maximum document frequency
)
```

**Adjust for your needs:**
- 📈 `max_features`: More = higher accuracy but slower
- 🔄 `ngram_range`: (1,2) captures 1-word and 2-word patterns
- 📊 `min_df`: Higher = faster but less comprehensive

### Test Size

In Streamlit app, adjustable slider (default 20%):
- **20%** = 80% train, 20% test (Standard)
- **10%** = More training data
- **50%** = More evaluation data

---

## 📚 Module Documentation

### 1. preprocessing/text_cleaning.py

**Purpose:** Text preprocessing and cleaning

**Key Class: `TextCleaner`**

```python
from preprocessing.text_cleaning import TextCleaner

cleaner = TextCleaner()
cleaned = cleaner.clean_text("Your text here...")
```

**Methods:**
- `clean_text(text)` - Complete preprocessing pipeline
- `remove_urls(text)` - Remove URLs
- `remove_html(text)` - Remove HTML tags
- `lowercase_text(text)` - Convert to lowercase
- `remove_stopwords(tokens)` - Remove common words
- `lemmatize_tokens(tokens)` - Word lemmatization
- `tokenize_text(text)` - Split into tokens

---

### 2. training/train_model.py

**Purpose:** Model training and prediction

**Key Class: `FakeNewsModel`**

```python
from training.train_model import FakeNewsModel

# Initialize
model = FakeNewsModel(model_type='logistic_regression')

# Train
metrics = model.train(texts, labels)

# Predict
result = model.predict("News article text")

# Save
model.save_model('model/model.pkl', 'model/vectorizer.pkl')

# Load
model.load_model('model/model.pkl', 'model/vectorizer.pkl')
```

**Methods:**
- `train(texts, labels)` - Train model
- `predict(text)` - Make prediction
- `save_model(model_path, vectorizer_path)` - Save model
- `load_model(model_path, vectorizer_path)` - Load model

**Return Format:**
```python
{
    'prediction': 0,              # 0=Real, 1=Fake
    'prediction_text': 'REAL',    # Human-readable
    'confidence': 0.95            # 0-1 confidence score
}
```

---

### 3. app/streamlit_app.py

**Purpose:** Web interface

**Pages:**
- 🏠 **Home** - Overview and quick start
- 🔍 **Predict News** - Make predictions
- 📊 **Train Model** - Train new models
- 📈 **Model Performance** - View metrics

**To run:**
```bash
streamlit run app/streamlit_app.py
```

---

## 🔍 How It Works

### Text Preprocessing Pipeline

```
Input Text
    ↓
Remove URLs & HTML
    ↓
Lowercase Conversion
    ↓
Remove Special Characters
    ↓
Remove Extra Spaces
    ↓
Tokenization (split into words)
    ↓
Remove Stopwords (common words)
    ↓
Lemmatization (reduce to base form)
    ↓
Output: Clean Text
```

### Model Training Pipeline

```
Raw Dataset (CSV)
    ↓
Preprocess All Texts
    ↓
Split data (80% train, 20% test)
    ↓
TF-IDF Vectorization
    ↓
Train ML Model
    ↓
Make Predictions on Test Set
    ↓
Calculate Metrics
    ↓
Save Model & Vectorizer
```

### Prediction Pipeline

```
User Input Text
    ↓
Preprocess Text
    ↓
TF-IDF Transform
    ↓
ML Model Prediction
    ↓
Extract Confidence
    ↓
Display Result
```

---

## 📈 Example Outputs

### Prediction Example 1: Real News ✅

**Input:**
> "Scientists at Stanford University have discovered a new approach to treat Alzheimer's disease using stem cells. The research, published in Nature Medicine, shows promising results in early trials."

**Output:**
```
Prediction: REAL NEWS ✅
Confidence: 94.2%
Model: Logistic Regression
```

---

### Prediction Example 2: Fake News ❌

**Input:**
> "SHOCKING: Billionaire secretly invents time machine, government tries to hide it! Click here to see the evidence the mainstream media doesn't want you to know!"

**Output:**
```
Prediction: FAKE NEWS ❌
Confidence: 89.7%
Model: Logistic Regression
```

---

### Training Output Example

```
============================================================
STARTING MODEL TRAINING
============================================================

[1/5] Preprocessing texts...
[2/5] Splitting data into training and testing sets...
    Training samples: 16000
    Testing samples: 4000
[3/5] Generating TF-IDF features...
    Feature dimensions: 5000
[4/5] Training logistic_regression model...
[5/5] Evaluating model...

============================================================
MODEL TRAINING COMPLETE
============================================================
Model Type: LOGISTIC_REGRESSION
Accuracy:  0.9432
Precision: 0.9287
Recall:    0.9156
F1-Score:  0.9221
============================================================

Classification Report:
              precision    recall  f1-score   support

        REAL       0.95      0.95      0.95      1987
        FAKE       0.93      0.92      0.92      2013

    accuracy                           0.94      4000
   macro avg       0.94      0.94      0.94      4000
weighted avg       0.94      0.94      0.94      4000
```

---

## 🆘 Troubleshooting

### Issue: "NLTK data not found"

**Solution:**
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

---

### Issue: "Model not found" in Streamlit app

**Solution:**
1. Go to "📊 Train Model" page
2. Click "🚀 Start Training"
3. Wait for training to complete
4. Model will be saved automatically

---

### Issue: "Streamlit command not found"

**Solution:**
```bash
# Reinstall streamlit
pip install --upgrade streamlit

# Or use python module
python -m streamlit run app/streamlit_app.py
```

---

### Issue: Slow Training on Large Datasets

**Solutions:**
1. Reduce `max_features` in vectorizer (default: 5000)
2. Reduce dataset size
3. Use faster model (Naive Bayes instead of SVM)
4. Use better hardware (GPU if available)

---

### Issue: Low Model Accuracy

**Solutions:**
1. **More data**: Larger dataset = better accuracy
2. **Better preprocessing**: Review text_cleaning.py
3. **Different model**: Try SVM or Naive Bayes
4. **Parameter tuning**: Adjust vectorizer parameters

---

## 🚀 Future Enhancements

### Potential Improvements

1. **Deep Learning Models**
   - LSTM Neural Networks
   - BERT Embeddings
   - Transformer models

2. **Advanced Feature Extraction**
   - Word2Vec embeddings
   - GloVe vectors
   - FastText

3. **Web Enhancement**
   - User authentication
   - Prediction history
   - Batch prediction

4. **Deployment**
   - Docker containerization
   - AWS/Cloud deployment
   - REST API

5. **Additional Features**
   - Multi-language support
   - Source credibility check
   - Real-time data ingestion

---

## 📞 Support & Questions

For issues or questions:

1. **Check Troubleshooting** section above
2. **Review README** thoroughly
3. **Check code comments** for explanations
4. **Test with sample data** first

---

## 📝 License

This project is open-source and available for educational purposes.

---

## 👨‍💻 Author

**BCA Data Science Student**
- Final Year Project
- December 2024

---

## 🙏 Acknowledgments

- Kaggle for fake news dataset
- NLTK for NLP toolkit
- Scikit-learn for ML algorithms
- Streamlit for web framework
- Python community

---

## 📞 Contact & References

- **NLTK Documentation:** https://www.nltk.org
- **Scikit-learn Docs:** https://scikit-learn.org
- **Streamlit Docs:** https://docs.streamlit.io
- **Kaggle Datasets:** https://kaggle.com/datasets

---

**Happy Predicting! 🎉**

*For bugs or improvements, feel free to update and enhance the code.*

---

Last Updated: December 2024
Version: 1.0.0
