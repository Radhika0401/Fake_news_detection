"""
Text Preprocessing Module for Fake News Detection
===================================================

This module handles all text cleaning and preprocessing operations.
It performs:
- Lowercase conversion
- Punctuation removal
- Stopword removal
- Tokenization
- Lemmatization

Author: BCA Data Science Student
"""

import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

try:
    nltk.data.find('corpora/omw-1.4')
except LookupError:
    nltk.download('omw-1.4')


class TextCleaner:
    """
    TextCleaner class handles all text preprocessing operations.
    
    Methods:
    --------
    clean_text(text) : str -> str
        Applies all preprocessing steps to the input text
    """
    
    def __init__(self):
        """Initialize TextCleaner with NLTK resources."""
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
    def remove_urls(self, text):
        """Remove URLs from text."""
        url_pattern = r'https?://\S+|www\.\S+'
        return re.sub(url_pattern, '', text)
    
    def remove_html(self, text):
        """Remove HTML tags from text."""
        html_pattern = r'<.*?>'
        return re.sub(html_pattern, '', text)
    
    def remove_special_characters(self, text):
        """Remove special characters and keep only alphanumeric and spaces."""
        text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
        return text
    
    def lowercase_text(self, text):
        """Convert text to lowercase."""
        return text.lower()
    
    def remove_stopwords(self, tokens):
        """Remove common stopwords from token list."""
        return [token for token in tokens if token not in self.stop_words]
    
    def remove_extra_spaces(self, text):
        """Remove extra whitespace."""
        return ' '.join(text.split())
    
    def lemmatize_tokens(self, tokens):
        """Apply lemmatization to tokens."""
        return [self.lemmatizer.lemmatize(token, pos='v') for token in tokens]
    
    def tokenize_text(self, text):
        """
        Tokenize text into words.
        
        Parameters:
        -----------
        text : str
            Input text to tokenize
            
        Returns:
        --------
        list : List of tokens
        """
        return word_tokenize(text)
    
    def clean_text(self, text):
        """
        Apply all preprocessing steps to text.
        
        Pipeline:
        1. Remove URLs
        2. Remove HTML tags
        3. Convert to lowercase
        4. Remove special characters
        5. Remove extra spaces
        6. Tokenize
        7. Remove stopwords
        8. Lemmatization
        
        Parameters:
        -----------
        text : str
            Raw input text
            
        Returns:
        --------
        str : Cleaned and preprocessed text
        """
        # Step 1: Remove URLs
        text = self.remove_urls(text)
        
        # Step 2: Remove HTML tags
        text = self.remove_html(text)
        
        # Step 3: Lowercase
        text = self.lowercase_text(text)
        
        # Step 4: Remove special characters
        text = self.remove_special_characters(text)
        
        # Step 5: Remove extra spaces
        text = self.remove_extra_spaces(text)
        
        # Step 6: Tokenize
        tokens = self.tokenize_text(text)
        
        # Step 7: Remove stopwords
        tokens = self.remove_stopwords(tokens)
        
        # Step 8: Lemmatization
        tokens = self.lemmatize_tokens(tokens)
        
        # Join tokens back into string
        cleaned_text = ' '.join(tokens)
        
        return cleaned_text


def preprocess_text_pipeline(text):
    """
    Convenience function to preprocess text using default TextCleaner instance.
    
    Parameters:
    -----------
    text : str
        Input text to preprocess
        
    Returns:
    --------
    str : Cleaned text
    """
    cleaner = TextCleaner()
    return cleaner.clean_text(text)


if __name__ == "__main__":
    # Example usage
    cleaner = TextCleaner()
    
    sample_text = """
    Check this fake news: https://example.com/fake-news
    This is a <b>sample</b> article!!! With lots of PUNCTUATION!!!
    """
    
    cleaned = cleaner.clean_text(sample_text)
    print("Original text:")
    print(sample_text)
    print("\nCleaned text:")
    print(cleaned)
