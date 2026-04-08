"""
Setup Validator Script for Fake News Detection System
=====================================================

This script verifies that all dependencies are properly installed
and that the system is ready to run.

Run with:
    python setup_validator.py
"""

import sys
import os

def print_header(text):
    """Print a formatted header."""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_python_version():
    """Check if Python version is compatible."""
    print_header("CHECKING PYTHON VERSION")
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version is compatible!")
        return True
    else:
        print("❌ Python 3.8+ required!")
        return False

def check_libraries():
    """Check if all required libraries are installed."""
    print_header("CHECKING REQUIRED LIBRARIES")
    
    libraries = {
        'pandas': 'Data processing',
        'numpy': 'Numerical computing',
        'nltk': 'NLP toolkit',
        'sklearn': 'Machine learning (scikit-learn)',
        'streamlit': 'Web framework',
        'matplotlib': 'Visualization'
    }
    
    all_good = True
    
    for lib, desc in libraries.items():
        try:
            __import__(lib)
            print(f"✅ {lib:15} - {desc}")
        except ImportError:
            print(f"❌ {lib:15} - NOT INSTALLED")
            all_good = False
    
    return all_good

def check_nltk_data():
    """Check if NLTK data is downloaded."""
    print_header("CHECKING NLTK DATA")
    
    import nltk
    
    required_data = {
        'tokenizers/punkt': 'Punkt tokenizer',
        'corpora/stopwords': 'Stopwords corpus',
        'corpora/wordnet': 'WordNet corpus',
        'corpora/omw-1.4': 'OMW corpus'
    }
    
    all_good = True
    
    for data_path, desc in required_data.items():
        try:
            nltk.data.find(data_path)
            print(f"✅ {desc}")
        except LookupError:
            print(f"❌ {desc} - NOT FOUND (downloading...)")
            try:
                nltk.download(data_path.split('/')[1], quiet=True)
                print(f"   ✅ Downloaded {desc}")
            except:
                print(f"   ❌ Failed to download {desc}")
                all_good = False
    
    return all_good

def check_project_structure():
    """Check if project directories exist."""
    print_header("CHECKING PROJECT STRUCTURE")
    
    required_dirs = [
        'preprocessing',
        'training',
        'app',
        'model',
        'dataset'
    ]
    
    all_good = True
    
    for dir_name in required_dirs:
        if os.path.isdir(dir_name):
            print(f"✅ {dir_name:20} - Found")
        else:
            print(f"❌ {dir_name:20} - NOT FOUND")
            all_good = False
    
    return all_good

def check_required_files():
    """Check if required Python files exist."""
    print_header("CHECKING REQUIRED FILES")
    
    required_files = {
        'preprocessing/text_cleaning.py': 'Text preprocessing module',
        'training/train_model.py': 'Model training module',
        'app/streamlit_app.py': 'Streamlit application',
        'requirements.txt': 'Dependencies file',
        'README.md': 'Documentation'
    }
    
    all_good = True
    
    for filepath, desc in required_files.items():
        if os.path.isfile(filepath):
            size = os.path.getsize(filepath)
            print(f"✅ {filepath:35} - {size:,} bytes")
        else:
            print(f"❌ {filepath:35} - NOT FOUND")
            all_good = False
    
    return all_good

def test_imports():
    """Test if modules can be imported."""
    print_header("TESTING IMPORTS")
    
    all_good = True
    
    try:
        from preprocessing.text_cleaning import TextCleaner
        print("✅ Can import TextCleaner")
    except Exception as e:
        print(f"❌ Cannot import TextCleaner: {e}")
        all_good = False
    
    try:
        from training.train_model import FakeNewsModel
        print("✅ Can import FakeNewsModel")
    except Exception as e:
        print(f"❌ Cannot import FakeNewsModel: {e}")
        all_good = False
    
    return all_good

def test_text_cleaning():
    """Test text cleaning functionality."""
    print_header("TESTING TEXT CLEANING")
    
    try:
        from preprocessing.text_cleaning import TextCleaner
        
        cleaner = TextCleaner()
        
        test_text = "Check this: https://example.com! This is a TEST... with CAPS!!!"
        cleaned = cleaner.clean_text(test_text)
        
        print(f"Input:  {test_text}")
        print(f"Output: {cleaned}")
        print("✅ Text cleaning works!")
        return True
    
    except Exception as e:
        print(f"❌ Text cleaning failed: {e}")
        return False

def run_all_checks():
    """Run all validation checks."""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*58 + "║")
    print("║" + "   FAKE NEWS DETECTION SYSTEM - SETUP VALIDATOR".center(58) + "║")
    print("║" + " "*58 + "║")
    print("╚" + "="*58 + "╝")
    
    results = {}
    
    # Run all checks
    results['Python Version'] = check_python_version()
    results['Required Libraries'] = check_libraries()
    results['NLTK Data'] = check_nltk_data()
    results['Project Structure'] = check_project_structure()
    results['Required Files'] = check_required_files()
    results['Module Imports'] = test_imports()
    results['Text Cleaning'] = test_text_cleaning()
    
    # Summary
    print_header("VALIDATION SUMMARY")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    for check, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}  {check}")
    
    print()
    print(f"Results: {passed}/{total} checks passed\n")
    
    if passed == total:
        print("✅ "+"="*56)
        print("✅  SYSTEM READY! You can now run the application:")
        print("✅  ")
        print("✅      streamlit run app/streamlit_app.py")
        print("✅  ")
        print("✅  OR")
        print("✅  ")
        print("✅      python -m streamlit run app/streamlit_app.py")
        print("✅"+"="*56+"\n")
        return True
    else:
        print("❌ "+"="*56)
        print("❌  SETUP INCOMPLETE!")
        print("❌  ")
        print("❌  Please fix the failed checks above.")
        print("❌  Run: pip install -r requirements.txt")
        print("❌  "+"="*56+"\n")
        return False

if __name__ == "__main__":
    success = run_all_checks()
    sys.exit(0 if success else 1)
