"""
Model Training Module for Fake News Detection
==============================================

This module handles:
- Loading and preparing dataset
- TF-IDF feature extraction
- Training classification models
- Model evaluation
- Model persistence (saving/loading)

Supported Models:
- Logistic Regression (Primary)
- Naive Bayes
- Support Vector Machine (SVM)

Author: BCA Data Science Student
"""

import os
import pickle
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import warnings

warnings.filterwarnings('ignore')

from preprocessing.text_cleaning import TextCleaner


class FakeNewsModel:
    """
    FakeNewsModel handles training and prediction for fake news detection.
    
    Attributes:
    -----------
    model : sklearn classifier
        The trained machine learning model
    vectorizer : TfidfVectorizer
        TF-IDF vectorizer for feature extraction
    cleaner : TextCleaner
        Text preprocessing object
    model_type : str
        Type of model used ('logistic_regression', 'naive_bayes', 'svm')
    """
    
    def __init__(self, model_type='logistic_regression'):
        """
        Initialize FakeNewsModel.
        
        Parameters:
        -----------
        model_type : str
            Type of model to use. Options: 'logistic_regression', 'naive_bayes', 'svm'
        """
        self.model = None
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=5,
            max_df=0.8
        )
        self.cleaner = TextCleaner()
        self.model_type = model_type
        self.accuracy = None
        self.precision = None
        self.recall = None
        self.f1 = None
        self.X_test = None
        self.y_test = None
        
        self._initialize_model(model_type)
    
    def _initialize_model(self, model_type):
        """Initialize the selected model."""
        if model_type == 'logistic_regression':
            self.model = LogisticRegression(max_iter=1000, random_state=42)
        elif model_type == 'naive_bayes':
            self.model = MultinomialNB()
        elif model_type == 'svm':
            self.model = LinearSVC(max_iter=2000, random_state=42)
        else:
            raise ValueError(f"Unknown model type: {model_type}")
    
    def load_dataset(self, filepath):
        """
        Load dataset from CSV file.
        
        Expected CSV format:
        - 'text' or 'content' : Article text
        - 'label' or 'label': 0 for Real, 1 for Fake
        
        Parameters:
        -----------
        filepath : str
            Path to CSV file
            
        Returns:
        --------
        tuple : (df, texts, labels) or None if file not found
        """
        if not os.path.exists(filepath):
            print(f"Dataset file not found at {filepath}")
            return None
        
        try:
            df = pd.read_csv(filepath)
            print(f"Dataset loaded successfully. Shape: {df.shape}")
            
            # Identify text and label columns
            text_columns = ['text', 'content', 'article', 'body', 'news']
            label_columns = ['label', 'target', 'fake', 'is_fake', 'class']
            
            text_col = None
            for col in text_columns:
                if col in df.columns:
                    text_col = col
                    break
            
            label_col = None
            for col in label_columns:
                if col in df.columns:
                    label_col = col
                    break
            
            if text_col is None or label_col is None:
                print(f"Available columns: {df.columns.tolist()}")
                raise ValueError("Could not find 'text' and 'label' columns")
            
            # Prepare texts and labels
            texts = df[text_col].astype(str).values
            labels = df[label_col].values
            
            # Handle label encoding (ensure 0 and 1)
            unique_labels = np.unique(labels)
            if len(unique_labels) == 2:
                labels = (labels == max(unique_labels)).astype(int)
            
            return df, texts, labels
        
        except Exception as e:
            print(f"Error loading dataset: {e}")
            return None
    
    def preprocess_texts(self, texts):
        """
        Preprocess all texts.
        
        Parameters:
        -----------
        texts : list or array
            Raw texts to preprocess
            
        Returns:
        --------
        list : Preprocessed texts
        """
        print("Preprocessing texts...")
        cleaned_texts = [self.cleaner.clean_text(text) for text in texts]
        return cleaned_texts
    
    def train(self, texts, labels, test_size=0.2, random_state=42):
        """
        Train the model on provided texts and labels.
        
        Parameters:
        -----------
        texts : list or array
            Text samples
        labels : list or array
            Corresponding labels (0 for Real, 1 for Fake)
        test_size : float
            Proportion of data to use for testing
        random_state : int
            Random seed for reproducibility
            
        Returns:
        --------
        dict : Training results with metrics
        """
        print("\n" + "="*60)
        print("STARTING MODEL TRAINING")
        print("="*60)
        
        # Step 1: Preprocess texts
        print("\n[1/5] Preprocessing texts...")
        cleaned_texts = self.preprocess_texts(texts)
        
        # Step 2: Split data
        print("[2/5] Splitting data into training and testing sets...")
        X_train, X_test, y_train, y_test = train_test_split(
            cleaned_texts, labels, test_size=test_size, random_state=random_state
        )
        
        print(f"    Training samples: {len(X_train)}")
        print(f"    Testing samples: {len(X_test)}")
        
        # Step 3: Vectorize texts
        print("[3/5] Generating TF-IDF features...")
        X_train_tfidf = self.vectorizer.fit_transform(X_train)
        X_test_tfidf = self.vectorizer.transform(X_test)
        
        print(f"    Feature dimensions: {X_train_tfidf.shape[1]}")
        
        # Step 4: Train model
        print(f"[4/5] Training {self.model_type} model...")
        self.model.fit(X_train_tfidf, y_train)
        
        # Step 5: Evaluate model
        print("[5/5] Evaluating model...")
        y_pred = self.model.predict(X_test_tfidf)
        
        # Calculate metrics
        self.accuracy = accuracy_score(y_test, y_pred)
        self.precision = precision_score(y_test, y_pred, zero_division=0)
        self.recall = recall_score(y_test, y_pred, zero_division=0)
        self.f1 = f1_score(y_test, y_pred, zero_division=0)
        self.X_test = X_test
        self.y_test = y_test
        
        # Print results
        print("\n" + "="*60)
        print("MODEL TRAINING COMPLETE")
        print("="*60)
        print(f"Model Type: {self.model_type.upper()}")
        print(f"Accuracy:  {self.accuracy:.4f}")
        print(f"Precision: {self.precision:.4f}")
        print(f"Recall:    {self.recall:.4f}")
        print(f"F1-Score:  {self.f1:.4f}")
        print("="*60 + "\n")
        
        # Print classification report
        print("Classification Report:")
        print(classification_report(y_test, y_pred, target_names=['REAL', 'FAKE']))
        
        # Print confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        print("Confusion Matrix:")
        print(f"                 Predicted REAL  Predicted FAKE")
        print(f"Actual REAL       {cm[0][0]:>6}          {cm[0][1]:>6}")
        print(f"Actual FAKE       {cm[1][0]:>6}          {cm[1][1]:>6}\n")
        
        return {
            'accuracy': self.accuracy,
            'precision': self.precision,
            'recall': self.recall,
            'f1': self.f1
        }
    
    def predict(self, text):
        """
        Predict whether a news article is fake or real.
        
        Parameters:
        -----------
        text : str
            News article text to predict
            
        Returns:
        --------
        dict : {
            'prediction': 0 (Real) or 1 (Fake),
            'prediction_text': 'REAL' or 'FAKE',
            'confidence': float between 0 and 1
        }
        """
        if self.model is None:
            raise ValueError("Model not trained yet. Call train() first.")
        
        # Preprocess text
        cleaned_text = self.cleaner.clean_text(text)
        
        # Vectorize
        text_tfidf = self.vectorizer.transform([cleaned_text])
        
        # Predict
        prediction = self.model.predict(text_tfidf)[0]
        
        # Get confidence
        if hasattr(self.model, 'predict_proba'):
            probabilities = self.model.predict_proba(text_tfidf)[0]
            confidence = max(probabilities)
        elif hasattr(self.model, 'decision_function'):
            decision_values = self.model.decision_function(text_tfidf)[0]
            confidence = abs(decision_values) / (1 + abs(decision_values))
        else:
            confidence = 0.5
        
        prediction_text = 'FAKE' if prediction == 1 else 'REAL'
        
        return {
            'prediction': prediction,
            'prediction_text': prediction_text,
            'confidence': float(confidence)
        }
    
    def save_model(self, model_path, vectorizer_path):
        """
        Save trained model and vectorizer to disk.
        
        Parameters:
        -----------
        model_path : str
            Path to save model pickle file
        vectorizer_path : str
            Path to save vectorizer pickle file
        """
        if self.model is None:
            raise ValueError("No model to save. Train a model first.")
        
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        os.makedirs(os.path.dirname(vectorizer_path), exist_ok=True)
        
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        
        with open(vectorizer_path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
        
        print(f"Model saved to: {model_path}")
        print(f"Vectorizer saved to: {vectorizer_path}")
    
    def load_model(self, model_path, vectorizer_path):
        """
        Load pre-trained model and vectorizer from disk.
        
        Parameters:
        -----------
        model_path : str
            Path to model pickle file
        vectorizer_path : str
            Path to vectorizer pickle file
        """
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
        
        with open(vectorizer_path, 'rb') as f:
            self.vectorizer = pickle.load(f)
        
        print(f"Model loaded from: {model_path}")
        print(f"Vectorizer loaded from: {vectorizer_path}")


def train_and_save_model(dataset_path, model_type='logistic_regression'):
    """
    Convenience function to train and save a model.
    
    Parameters:
    -----------
    dataset_path : str
        Path to dataset CSV
    model_type : str
        Type of model to train
        
    Returns:
    --------
    FakeNewsModel : Trained model object
    """
    fm = FakeNewsModel(model_type=model_type)
    
    # Load dataset
    result = fm.load_dataset(dataset_path)
    if result is None:
        print("Failed to load dataset")
        return None
    
    df, texts, labels = result
    
    # Train
    fm.train(texts, labels)
    
    # Save
    model_path = 'model/fake_news_model.pkl'
    vectorizer_path = 'model/vectorizer.pkl'
    fm.save_model(model_path, vectorizer_path)
    
    return fm


if __name__ == "__main__":
    print("This module is meant to be imported and used in other scripts.")
    print("See streamlit_app.py for usage examples.")
