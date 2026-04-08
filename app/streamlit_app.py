"""
Streamlit Web App for Fake News Detection System
================================================

This is the main user interface for the Fake News Detection System.

Features:
- Upload CSV dataset for model training
- Enter news article for prediction
- View prediction results with confidence
- View model performance metrics
- Compare multiple models

To run this app:
    streamlit run app/streamlit_app.py

Author: BCA Data Science Student
"""

import streamlit as st
import pandas as pd
import numpy as np
import os
import sys
import pickle
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from training.train_model import FakeNewsModel
from preprocessing.text_cleaning import TextCleaner


# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Fake News Detection System",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main {
        padding-top: 2rem;
    }
    .prediction-box-real {
        background-color: #d4edda;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #28a745;
    }
    .prediction-box-fake {
        background-color: #f8d7da;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #dc3545;
    }
    .metric-box {
        background-color: #e7f3ff;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #0066cc;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def get_model_paths(model_type):
    """Get paths for model and vectorizer files."""
    base_path = Path(__file__).parent.parent / "model"
    model_path = base_path / f"fake_news_model_{model_type}.pkl"
    vectorizer_path = base_path / f"vectorizer_{model_type}.pkl"
    return str(model_path), str(vectorizer_path)


def model_exists(model_type):
    """Check if a model has been trained and saved."""
    model_path, vectorizer_path = get_model_paths(model_type)
    return os.path.exists(model_path) and os.path.exists(vectorizer_path)


def load_saved_model(model_type):
    """Load a previously trained model."""
    try:
        model_path, vectorizer_path = get_model_paths(model_type)
        fm = FakeNewsModel(model_type=model_type)
        fm.load_model(model_path, vectorizer_path)
        return fm
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None


def create_sample_dataset():
    """Create a sample dataset for demonstration."""
    sample_data = {
        'text': [
            'Scientists discover new cure for cancer in groundbreaking research',
            'Proven: Drinking water cures all diseases and makes you 100 years old',
            'Stock market rises following positive economic indicators',
            'Aliens spotted in New York City according to unreliable sources',
            'New smartphone has better battery life and faster processor',
            'Government secretly controls your mind through 5G towers',
            'Climate change poses significant threats to global ecosystems',
            'The moon landing was faked and never happened scientists confirm',
            'University releases new study on health benefits of exercise',
            'Celebrities endorse miracle weight loss pill that doctors hate'
        ],
        'label': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]  # 0=Real, 1=Fake
    }
    return pd.DataFrame(sample_data)


# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.title("📰 Fake News Detection")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select Page:",
    ["🏠 Home", "🔍 Predict News", "📊 Train Model", "📈 Model Performance"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### About This Project
This system uses NLP and Machine Learning to detect fake news articles.

**Technologies Used:**
- Python, Pandas, NumPy
- NLTK for NLP
- Scikit-learn for ML
- Streamlit for UI

**Models Supported:**
- Logistic Regression (Primary)
- Naive Bayes
- Support Vector Machine
""")


# ============================================================================
# PAGE: HOME
# ============================================================================

if page == "🏠 Home":
    st.title("📰 Fake News Detection System")
    st.markdown("*Powered by NLP and Machine Learning*")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### What This System Does:
        
        This intelligent system analyzes news articles and determines whether they are:
        - **REAL NEWS** ✅ - Trustworthy and factual
        - **FAKE NEWS** ❌ - Misinformation or unreliable
        
        ### How It Works:
        
        1. **Text Preprocessing** - Cleans the article text
            - Removes URLs, HTML tags
            - Converts to lowercase
            - Removes stopwords
            - Lemmatization
        
        2. **Feature Extraction** - Converts text to numbers
            - TF-IDF vectorization
            - Captures word importance
        
        3. **Machine Learning** - Makes predictions
            - Trained on large fake news dataset
            - Multiple model options
            - Provides confidence scores
        
        4. **Result Display** - Shows prediction
            - Clear REAL/FAKE label
            - Confidence percentage
            - Model accuracy metrics
        """)
    
    with col2:
        st.markdown("""
        ### Quick Start:
        
        **Step 1️⃣ - Train a Model**
        - Go to "📊 Train Model"
        - Upload your dataset or use sample data
        - Choose a model type
        - Wait for training to complete
        
        **Step 2️⃣ - Make Predictions**
        - Go to "🔍 Predict News"
        - Enter a news headline or article
        - Click "Analyze News"
        - View the result!
        
        **Step 3️⃣ - Check Performance**
        - Go to "📈 Model Performance"
        - See accuracy, precision, recall metrics
        - Compare different models
        
        ### Example Inputs:
        
        **Real News:**
        > "Scientists at Harvard discover new treatment for Alzheimer's disease"
        
        **Fake News:**
        > "Billionaire secretly invents time machine, governments cover it up"
        """)
    
    st.markdown("---")
    st.info("👉 Start by going to **'📊 Train Model'** to train your first model!")


# ============================================================================
# PAGE: PREDICT NEWS
# ============================================================================

elif page == "🔍 Predict News":
    st.title("🔍 Predict News Article")
    st.markdown("Enter a news article and the model will predict if it's real or fake.")
    
    # Model selection
    col1, col2 = st.columns([2, 1])
    
    with col1:
        model_type = st.selectbox(
            "Select Model:",
            ['logistic_regression', 'naive_bayes', 'svm'],
            format_func=lambda x: x.replace('_', ' ').title()
        )
    
    with col2:
        model_status = "✅ Available" if model_exists(model_type) else "❌ Not Available"
        st.write(f"**Status:** {model_status}")
    
    if not model_exists(model_type):
        st.warning(f"⚠️ Model '{model_type.replace('_', ' ').title()}' not found. Please train it first in the Training section.")
    else:
        # Input method selection
        input_method = st.radio("Select input method:", ["Text Area", "Sample Examples"])
        
        news_text = ""
        
        if input_method == "Text Area":
            news_text = st.text_area(
                "Enter the news article:",
                value="",
                height=200,
                placeholder="Paste your news article here..."
            )
        else:
            examples = {
                "Real News Example 1": "Scientists at MIT develop new renewable energy technology that could reduce carbon emissions by 50%.",
                "Real News Example 2": "Technology giants announce partnership to improve cybersecurity standards across industries.",
                "Fake News Example 1": "Celebrity reveals secret to eternal youth - doctors don't want you to know this trick!",
                "Fake News Example 2": "Government secretly creates weather control device to cause hurricanes, massive cover-up exposed!"
            }
            
            selected_example = st.selectbox("Choose an example:", list(examples.keys()))
            news_text = examples[selected_example]
            
            st.text_area(
                "Article Text:",
                value=news_text,
                height=150,
                disabled=True
            )
        
        if st.button("🚀 Analyze News", key="predict_button"):
            if news_text.strip() == "":
                st.error("❌ Please enter some text to analyze!")
            else:
                with st.spinner("Analyzing article..."):
                    try:
                        # Load model
                        model = load_saved_model(model_type)
                        
                        if model is None:
                            st.error("Could not load model")
                        else:
                            # Make prediction
                            result = model.predict(news_text)
                            
                            # Display results
                            st.markdown("---")
                            st.subheader("📊 Prediction Result")
                            
                            col1, col2, col3 = st.columns(3)
                            
                            with col1:
                                prediction = result['prediction_text']
                                if prediction == "REAL":
                                    st.markdown("""
                                    <div class="prediction-box-real">
                                        <h2 style="margin: 0; color: #155724;">✅ REAL NEWS</h2>
                                        <small>Article appears to be genuine</small>
                                    </div>
                                    """, unsafe_allow_html=True)
                                else:
                                    st.markdown("""
                                    <div class="prediction-box-fake">
                                        <h2 style="margin: 0; color: #721c24;">❌ FAKE NEWS</h2>
                                        <small>Article appears to be misinformation</small>
                                    </div>
                                    """, unsafe_allow_html=True)
                            
                            with col2:
                                confidence = result['confidence'] * 100
                                st.metric("Confidence", f"{confidence:.1f}%")
                            
                            with col3:
                                st.metric("Model", model_type.replace('_', ' ').title())
                            
                            # Additional info
                            st.markdown("---")
                            
                            info_col1, info_col2 = st.columns(2)
                            
                            with info_col1:
                                st.info(f"""
                                **Prediction Details:**
                                - **Result**: {result['prediction_text']}
                                - **Confidence**: {result['confidence']*100:.2f}%
                                - **Model Used**: {model_type.replace('_', ' ').title()}
                                """)
                            
                            with info_col2:
                                st.success(f"""
                                **Interpretation:**
                                - High confidence (>80%) means strong prediction
                                - Medium confidence (50-80%) means uncertain
                                - Always verify important news with multiple sources
                                """)
                    
                    except Exception as e:
                        st.error(f"Error during prediction: {e}")


# ============================================================================
# PAGE: TRAIN MODEL
# ============================================================================

elif page == "📊 Train Model":
    st.title("📊 Train New Model")
    st.markdown("Train a machine learning model using your own dataset or sample data.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Select Dataset")
        
        dataset_source = st.radio(
            "Choose data source:",
            ["Use Sample Data", "Upload CSV File"]
        )
        
        if dataset_source == "Use Sample Data":
            df = create_sample_dataset()
            st.success("✅ Sample dataset loaded!")
            st.write(f"**Dataset shape:** {df.shape}")
            st.dataframe(df, use_container_width=True)
        else:
            uploaded_file = st.file_uploader(
                "Upload CSV file",
                type=['csv'],
                help="CSV should have 'text' and 'label' columns"
            )
            
            if uploaded_file is not None:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ File loaded! Shape: {df.shape}")
                st.dataframe(df.head(), use_container_width=True)
            else:
                df = None
                st.info("Upload a CSV file to proceed")
    
    with col2:
        st.subheader("Training Configuration")
        
        model_type = st.selectbox(
            "Select Model Type:",
            ['logistic_regression', 'naive_bayes', 'svm'],
            format_func=lambda x: x.replace('_', ' ').title()
        )
        
        test_size = st.slider(
            "Test Size (proportion):",
            min_value=0.1,
            max_value=0.5,
            value=0.2,
            step=0.05
        )
        
        st.markdown("---")
        st.markdown("""
        ### Training Parameters:
        - **Model**: Selected ML algorithm
        - **Test Size**: Data used for testing
        - **Features**: TF-IDF with max 5000 features
        - **Preprocessing**: Full text cleaning pipeline
        """)
    
    st.markdown("---")
    
    if df is not None:
        if st.button("🚀 Start Training", key="train_button", use_container_width=True):
            with st.spinner("Training model... This may take a few minutes."):
                try:
                    # Prepare data
                    if 'text' not in df.columns:
                        st.error("CSV must have a 'text' column")
                    elif 'label' not in df.columns:
                        st.error("CSV must have a 'label' column")
                    else:
                        texts = df['text'].astype(str).values
                        labels = df['label'].values
                        
                        # Create and train model
                        model = FakeNewsModel(model_type=model_type)
                        metrics = model.train(texts, labels, test_size=test_size)
                        
                        # Save model
                        model_path, vectorizer_path = get_model_paths(model_type)
                        model.save_model(model_path, vectorizer_path)
                        
                        st.success("✅ Model trained and saved successfully!")
                        
                        # Display metrics
                        st.markdown("---")
                        st.subheader("📈 Training Results")
                        
                        col1, col2, col3, col4 = st.columns(4)
                        
                        with col1:
                            st.metric("Accuracy", f"{metrics['accuracy']:.4f}", "🎯")
                        
                        with col2:
                            st.metric("Precision", f"{metrics['precision']:.4f}", "🔍")
                        
                        with col3:
                            st.metric("Recall", f"{metrics['recall']:.4f}", "🎪")
                        
                        with col4:
                            st.metric("F1-Score", f"{metrics['f1']:.4f}", "⚖️")
                        
                        st.session_state[f'model_{model_type}_trained'] = True
                
                except Exception as e:
                    st.error(f"Error during training: {e}")
    else:
        st.warning("⚠️ Please select a dataset first")


# ============================================================================
# PAGE: MODEL PERFORMANCE
# ============================================================================

elif page == "📈 Model Performance":
    st.title("📈 Model Performance Metrics")
    st.markdown("View detailed performance metrics of trained models.")
    
    # Check available models
    available_models = {}
    for model_type in ['logistic_regression', 'naive_bayes', 'svm']:
        if model_exists(model_type):
            available_models[model_type] = True
    
    if not available_models:
        st.warning("⚠️ No models found. Please train a model first in the '📊 Train Model' section.")
    else:
        # Display available models
        st.subheader("✅ Trained Models Available:")
        
        cols = st.columns(len(available_models))
        for idx, model_name in enumerate(available_models.keys()):
            with cols[idx]:
                st.success(f"✅ {model_name.replace('_', ' ').title()}")
        
        st.markdown("---")
        
        # Performance comparison
        st.subheader("📊 Model Comparison")
        
        comparison_data = []
        
        for model_type in available_models.keys():
            try:
                model = load_saved_model(model_type)
                if model and model.accuracy is not None:
                    comparison_data.append({
                        'Model': model_type.replace('_', ' ').title(),
                        'Accuracy': round(model.accuracy, 4),
                        'Precision': round(model.precision, 4),
                        'Recall': round(model.recall, 4),
                        'F1-Score': round(model.f1, 4)
                    })
            except:
                pass
        
        if comparison_data:
            df_comparison = pd.DataFrame(comparison_data)
            st.dataframe(df_comparison, use_container_width=True)
            
            # Visualizations
            st.markdown("---")
            st.subheader("📊 Visual Comparison")
            
            if len(comparison_data) > 0:
                col1, col2 = st.columns(2)
                
                with col1:
                    import matplotlib.pyplot as plt
                    
                    fig, ax = plt.subplots(figsize=(8, 6))
                    models_list = [d['Model'] for d in comparison_data]
                    accuracy_list = [d['Accuracy'] for d in comparison_data]
                    
                    bars = ax.bar(models_list, accuracy_list, color=['#2ecc71', '#3498db', '#e74c3c'])
                    ax.set_ylabel('Accuracy', fontsize=12)
                    ax.set_title('Model Accuracy Comparison', fontsize=14, fontweight='bold')
                    ax.set_ylim([0, 1])
                    
                    # Add value labels on bars
                    for bar in bars:
                        height = bar.get_height()
                        ax.text(bar.get_x() + bar.get_width()/2., height,
                               f'{height:.4f}', ha='center', va='bottom', fontsize=10)
                    
                    plt.xticks(rotation=45, ha='right')
                    plt.tight_layout()
                    st.pyplot(fig)
                
                with col2:
                    fig, ax = plt.subplots(figsize=(8, 6))
                    
                    metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
                    x = np.arange(len(metrics))
                    width = 0.25
                    
                    for i, data in enumerate(comparison_data):
                        values = [data[m] for m in metrics]
                        ax.bar(x + i*width, values, width, label=data['Model'])
                    
                    ax.set_ylabel('Score', fontsize=12)
                    ax.set_title('Performance Metrics Comparison', fontsize=14, fontweight='bold')
                    ax.set_xticks(x + width)
                    ax.set_xticklabels(metrics)
                    ax.set_ylim([0, 1])
                    ax.legend()
                    
                    plt.xticks(rotation=45, ha='right')
                    plt.tight_layout()
                    st.pyplot(fig)
        
        st.markdown("---")
        st.info("""
        **Understanding Metrics:**
        - **Accuracy**: Overall correctness of predictions
        - **Precision**: Among predicted fake news, how many are actually fake
        - **Recall**: Among actual fake news, how many did the model find
        - **F1-Score**: Harmonic mean of precision and recall
        """)


# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 12px;">
    <p>Fake News Detection System | BCA Data Science Project | 2024</p>
    <p>Built with Python, Scikit-learn, NLTK, and Streamlit</p>
</div>
""", unsafe_allow_html=True)
