"""
Automatic Setup Script for Fake News Detection System
====================================================

This script automates the entire setup process.

Usage:
    python initialize_project.py

What it does:
1. Creates necessary directories
2. Downloads NLTK data
3. Validates installation
4. Shows next steps
"""

import sys
import os
import subprocess

def run_command(cmd):
    """Run a shell command."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def print_header(text):
    """Print formatted header."""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

def main():
    """Main setup."""
    print_header("FAKE NEWS DETECTION SYSTEM - AUTOMATIC SETUP")
    
    # Step 1: Check Python
    print("[1/6] Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} found\n")
    else:
        print("❌ Python 3.8+ required")
        return False
    
    # Step 2: Check/Create directories
    print("[2/6] Checking project directories...")
    dirs = ['preprocessing', 'training', 'app', 'model', 'dataset']
    for d in dirs:
        if os.path.isdir(d):
            print(f"✅ {d}/ exists")
        else:
            os.makedirs(d, exist_ok=True)
            print(f"✅ Created {d}/")
    print()
    
    # Step 3: Check files
    print("[3/6] Checking required files...")
    files = [
        'preprocessing/text_cleaning.py',
        'training/train_model.py',
        'app/streamlit_app.py',
        'requirements.txt'
    ]
    all_exist = True
    for f in files:
        if os.path.isfile(f):
            print(f"✅ {f}")
        else:
            print(f"❌ {f} MISSING")
            all_exist = False
    
    if not all_exist:
        print("\n❌ Some files are missing!")
        return False
    print()
    
    # Step 4: Check dependencies
    print("[4/6] Checking Python packages...")
    packages = ['pandas', 'numpy', 'nltk', 'sklearn', 'streamlit', 'matplotlib']
    missing = []
    for pkg in packages:
        try:
            __import__(pkg)
            print(f"✅ {pkg}")
        except ImportError:
            print(f"❌ {pkg} NOT INSTALLED")
            missing.append(pkg)
    print()
    
    if missing:
        print("[Installing missing packages...]")
        success, _, err = run_command(f"{sys.executable} -m pip install -r requirements.txt")
        if success:
            print("✅ Packages installed\n")
        else:
            print(f"❌ Installation failed: {err}\n")
            return False
    
    # Step 5: Download NLTK data
    print("[5/6] Setting up NLTK data...")
    try:
        import nltk
        
        required_data = [
            'punkt',
            'stopwords',
            'wordnet',
            'omw-1.4'
        ]
        
        for data in required_data:
            try:
                nltk.data.find(f'tokenizers/{data}' if data == 'punkt' 
                               else f'corpora/{data}')
                print(f"✅ {data}")
            except LookupError:
                print(f"   Downloading {data}...")
                nltk.download(data, quiet=True)
                print(f"✅ {data} downloaded")
    except Exception as e:
        print(f"⚠️  Could not setup NLTK: {e}")
    print()
    
    # Step 6: Final check
    print("[6/6] Running validation...")
    success, _, _ = run_command(f"{sys.executable} setup_validator.py")
    if success:
        print("✅ All checks passed!\n")
    else:
        print("⚠️  Some checks may have failed\n")
    
    # Summary
    print_header("SETUP COMPLETE!")
    print("""
✅ Your Fake News Detection System is ready!

NEXT STEPS:

1. Start the application:
   streamlit run app/streamlit_app.py
   
   OR
   
   python -m streamlit run app/streamlit_app.py

2. Open browser to: http://localhost:8501

3. Go to "📊 Train Model" page

4. Use sample data to train your first model

5. Go to "🔍 Predict News" to make predictions

6. Check "📈 Model Performance" to see metrics

DOCUMENTATION:
- Quick Start: QUICKSTART.md
- Full Docs: README.md
- Project Info: PROJECT_DOCUMENTATION.md

TROUBLESHOOTING:
If you encounter issues:
1. Run: python setup_validator.py
2. Check: QUICKSTART.md troubleshooting section
3. Reinstall: pip install -r requirements.txt

DOWNLOADING KAGGLE DATASET (optional):
To use the full Kaggle dataset:
1. Create Kaggle account
2. Get API token
3. Run: python download_kaggle_dataset.py

HAPPY PREDICTING! 🎉
    """)
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nSetup cancelled")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
