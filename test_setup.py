#!/usr/bin/env python3
"""
Test script to verify the COVID-19 visualization project setup
"""

def test_imports():
    """Test if all required packages can be imported"""
    print("🧪 Testing package imports...")
    
    try:
        import pandas as pd
        print("✅ pandas imported successfully")
    except ImportError as e:
        print(f"❌ pandas import failed: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("✅ matplotlib imported successfully")
    except ImportError as e:
        print(f"❌ matplotlib import failed: {e}")
        return False
    
    try:
        import seaborn as sns
        print("✅ seaborn imported successfully")
    except ImportError as e:
        print(f"❌ seaborn import failed: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy imported successfully")
    except ImportError as e:
        print(f"❌ numpy import failed: {e}")
        return False
    
    try:
        import requests
        print("✅ requests imported successfully")
    except ImportError as e:
        print(f"❌ requests import failed: {e}")
        return False
    
    try:
        import tqdm
        print("✅ tqdm imported successfully")
    except ImportError as e:
        print(f"❌ tqdm import failed: {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality of the packages"""
    print("\n🧪 Testing basic functionality...")
    
    try:
        import pandas as pd
        import numpy as np
        
        # Test pandas DataFrame creation
        df = pd.DataFrame({
            'date': pd.date_range('2020-01-01', periods=10),
            'cases': np.random.randint(0, 1000, 10),
            'deaths': np.random.randint(0, 100, 10)
        })
        print("✅ Pandas DataFrame creation works")
        
        # Test matplotlib plotting
        import matplotlib.pyplot as plt
        plt.figure(figsize=(8, 6))
        plt.plot(df['date'], df['cases'])
        plt.title('Test Plot')
        plt.close()  # Close to avoid displaying
        print("✅ Matplotlib plotting works")
        
        # Test seaborn
        import seaborn as sns
        sns.set_style("whitegrid")
        print("✅ Seaborn styling works")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def check_dataset():
    """Check if the dataset file exists"""
    import os
    
    print("\n🧪 Checking dataset...")
    
    if os.path.exists("owid-covid-data.csv"):
        file_size = os.path.getsize("owid-covid-data.csv") / (1024 * 1024)  # MB
        print(f"✅ Dataset file found: {file_size:.2f} MB")
        return True
    else:
        print("⚠️  Dataset file not found")
        print("   Run: python download_dataset.py")
        return False

def main():
    """Run all tests"""
    print("🦠 COVID-19 Visualization Project - Setup Test")
    print("="*50)
    
    # Test imports
    imports_ok = test_imports()
    
    # Test functionality
    functionality_ok = test_basic_functionality()
    
    # Check dataset
    dataset_ok = check_dataset()
    
    print("\n" + "="*50)
    print("📊 TEST RESULTS")
    print("="*50)
    
    if imports_ok and functionality_ok:
        print("✅ All packages working correctly!")
        print("✅ Environment ready for COVID-19 visualization")
        
        if dataset_ok:
            print("✅ Dataset available - ready to run analysis!")
            print("   Run: python covid_trends_visualization.py")
        else:
            print("⚠️  Dataset missing - download required")
            print("   Run: python download_dataset.py")
    else:
        print("❌ Some tests failed")
        print("   Please install missing packages:")
        print("   pip install -r requirements.txt")
    
    print("\n🎯 Next steps:")
    if not dataset_ok:
        print("1. Download dataset: python download_dataset.py")
    print("2. Run visualization: python covid_trends_visualization.py")

if __name__ == "__main__":
    main()
