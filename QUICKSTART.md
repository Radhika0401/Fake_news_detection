# 🚀 Quick Start Guide - Fake News Detection System

## Setup Instructions (5 minutes)

### Prerequisites
- Windows/Mac/Linux
- Python 3.8 or higher
- 500 MB free disk space
- Internet connection (for first run)

### Step-by-Step Setup

#### 1. Open Command Prompt/Terminal
- **Windows**: Press `Win + R`, type `cmd`, press Enter
- **Mac/Linux**: Open Terminal application

#### 2. Navigate to Project Folder
```bash
cd fake-news-detection
```

#### 3. Create Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal line.

#### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

Wait for 2-3 minutes for installation to complete.

#### 5. Run the Application
```bash
streamlit run app/streamlit_app.py
```

A browser window will automatically open at `http://localhost:8501`

---

## Using the Application

### First Time Setup

1. **Open the app**
   - You should see the Home page
   - Read the overview and instructions

2. **Train a Model**
   - Click on **"📊 Train Model"** in sidebar
   - Select "Use Sample Data" (easier for first time)
   - Choose a model: **Logistic Regression** (recommended)
   - Click **"🚀 Start Training"**
   - Wait for training to complete (~1 minute)
   - You'll see ✅ Success message when done

3. **Make Predictions**
   - Click on **"🔍 Predict News"** in sidebar
   - You should see a dropdown showing "✅ Available" models
   - Enter a news article in the text box
   - Click **"🚀 Analyze News"**
   - View the prediction result

4. **Check Performance**
   - Click on **"📈 Model Performance"** in sidebar
   - See detailed metrics: Accuracy, Precision, Recall, F1-Score
   - Compare models side-by-side

---

## Project Workflow

### Complete Workflow from Scratch

1. **Train Logistic Regression**
   - Train Model → Sample Data → Logistic Regression → Start Training
   
2. **Test Prediction**
   - Predict News → Enter text → Analyze News → See result

3. **Train Naive Bayes**
   - Train Model → Naive Bayes → Start Training

4. **Compare Models**
   - Model Performance → See all metrics in table

5. **Test Different Inputs**
   - Predict News → Try different articles → See different results

---

## Sample Test Inputs

### Real News Examples (Should predict REAL ✅)

1. **Technology News**
   > "Apple announced new iPhone 15 Pro with improved features and camera quality"

2. **Science News**
   > "Researchers at MIT discover new method for producing clean energy"

3. **Business News**
   > "Meta reports quarterly earnings exceeding analyst expectations"

4. **Healthcare News**
   > "FDA approves new treatment for diabetes in clinical trials"

---

### Fake News Examples (Should predict FAKE ❌)

1. **Health Misinformation**
   > "This One Crazy Trick Will Make You Lose 50 Pounds Overnight - Doctors Hate This!"

2. **Conspiracy Theory**
   > "Government Admits Creating Secret Weather Control Devices"

3. **Sensational Claim**
   > "Celebrity Reveals Shocking Secret That Celebrities Don't Want You To Know"

4. **Implausible Story**
   > "Billionaire Successfully Builds Time Machine, NASA Covers It Up"

---

## File Locations

### Important Files to Know

```
fake-news-detection/
├── app/streamlit_app.py          ← Main application (run this)
├── preprocessing/text_cleaning.py ← Text processing
├── training/train_model.py       ← Model training
├── dataset/sample_fake_news.csv  ← Sample data
├── model/                        ← Trained models saved here
└── requirements.txt              ← Dependencies
```

### Model Files Location
After training, models are saved in `model/` folder:
- `fake_news_model_logistic_regression.pkl` - Logistic Regression model
- `fake_news_model_naive_bayes.pkl` - Naive Bayes model
- `fake_news_model_svm.pkl` - SVM model
- `vectorizer_*.pkl` - TF-IDF vectorizers

---

## Common Issues & Solutions

### Issue: "command not found: streamlit"

**Solution:**
```bash
python -m streamlit run app/streamlit_app.py
```

---

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

### Issue: Port 8501 already in use

**Solution:** Close other Streamlit apps, or specify different port:
```bash
streamlit run app/streamlit_app.py --server.port 8502
```

---

### Issue: Training finishes instantly with no results

**Solution:** Need to add data. Go to Train Model, add CSV file first.

---

### Issue: Model not showing in Predict page

**Solution:** Train the model first in "Train Model" page.

---

## Performance Tips

### For Faster Training
- Use fewer data samples initially
- Reduce `max_features` in `training/train_model.py`
- Use Naive Bayes (faster than SVM)

### For Better Accuracy
- Use larger dataset (1000+ samples)
- Keep default TF-IDF parameters
- Use Logistic Regression or SVM

### For Production Use
- Train on complete dataset (10,000+ samples)
- Save models to use later
- Test on real news articles

---

## File Structure Explanation

### preprocessing/text_cleaning.py
- **Purpose**: Cleans raw text
- **Functions**: Remove URLs, HTML, stopwords, lemmatization
- **Used by**: train_model.py and streamlit_app.py

### training/train_model.py
- **Purpose**: Trains ML models
- **Classes**: FakeNewsModel
- **Features**: Multiple models, metrics, prediction

### app/streamlit_app.py
- **Purpose**: Web interface
- **Pages**: 4 pages for different functions
- **Features**: Training, prediction, metrics display

---

## Customization Guide

### Change Model Parameters

In `training/train_model.py`, find this section:
```python
self.vectorizer = TfidfVectorizer(
    max_features=5000,        # Change this
    ngram_range=(1, 2),       # Change this
    min_df=5,                 # Change this
    max_df=0.8                # Change this
)
```

**What each parameter does:**
- `max_features`: Higher = more accurate but slower
- `ngram_range`: (1,3) captures 3-word phrases
- `min_df`: Higher = faster but might miss patterns
- `max_df`: Lower = removes more common words

---

### Use Your Own Dataset

1. **Prepare CSV file** with columns:
   - `text` - Article content
   - `label` - 0 for real, 1 for fake

2. **Place in**: `dataset/your_file.csv`

3. **Upload in app**: Train Model → Upload CSV File

---

## Advanced Usage

### Train from Python Script

Create `train.py`:
```python
from training.train_model import FakeNewsModel
import pandas as pd

# Load data
df = pd.read_csv('dataset/my_data.csv')

# Train model
model = FakeNewsModel('logistic_regression')
metrics = model.train(df['text'].values, df['label'].values)

# Save
model.save_model('model/my_model.pkl', 'model/my_vectorizer.pkl')

print(f"Accuracy: {metrics['accuracy']:.4f}")
```

Run with:
```bash
python train.py
```

---

### Make Predictions from Python

```python
from training.train_model import FakeNewsModel

# Load model
model = FakeNewsModel()
model.load_model('model/fake_news_model_logistic_regression.pkl',
                 'model/vectorizer_logistic_regression.pkl')

# Predict
result = model.predict("Your news article here")
print(result)
# {'prediction': 0, 'prediction_text': 'REAL', 'confidence': 0.92}
```

---

## Project Enhancements

### Add Your Own Features

**In `preprocessing/text_cleaning.py`:**
- Add sentiment analysis
- Extract named entities
- Count sentence length
- Detect language

**In `training/train_model.py`:**
- Try other models (GradientBoosting, RandomForest)
- Implement cross-validation
- Add hyperparameter tuning

**In `app/streamlit_app.py`:**
- Add new pages
- Improve visualizations
- Add model comparison charts

---

## Frequently Asked Questions

**Q: How accurate is this system?**
A: With proper training data, can achieve 90-95% accuracy.

**Q: Can I use this for production?**
A: Yes, but retrain with larger, more recent dataset.

**Q: How do I improve accuracy?**
A: Use larger dataset, try different models, fine-tune parameters.

**Q: Can I add more models?**
A: Yes, modify `training/train_model.py` to add XGBoost, etc.

**Q: Is this system copyright protected?**
A: No, it's open-source for educational use.

**Q: Can I deploy this online?**
A: Yes, use Streamlit Cloud, Heroku, or AWS.

---

## Next Steps

1. ✅ **Complete Setup** - Follow steps above
2. ✅ **Train First Model** - Use sample data
3. ✅ **Test Predictions** - Try different articles
4. ✅ **Explore Metrics** - View performance
5. ✅ **Use Real Data** - Download from Kaggle
6. ✅ **Enhance System** - Add more features
7. ✅ **Deploy Online** - Share with others

---

## Troubleshooting Video Guide

**Issue: Doesn't start?**
1. Check Python version: `python --version`
2. Activate virtual environment
3. Install requirements: `pip install -r requirements.txt`
4. Run app: `streamlit run app/streamlit_app.py`

**Issue: Models don't save?**
1. Check `model/` folder exists
2. Check disk space available
3. Check file permissions

**Issue: Predictions are slow?**
1. Close other applications
2. Use smaller dataset
3. Try different model

---

## Support Resources

- 📖 **README.md** - Complete documentation
- 📝 **Code comments** - In each Python file
- 🎓 **Streamlit docs** - https://docs.streamlit.io
- 🤖 **NLTK docs** - https://www.nltk.org
- 📘 **Scikit-learn** - https://scikit-learn.org

---

**You're all set! Start with the Quick Start above. Good luck! 🎉**
