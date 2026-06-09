"""
Health Check & Verification Script for AI Business Intelligence Dashboard
Verifies installation, data files, and API connectivity
"""

import sys
import os
from pathlib import Path


def check_python_version():
    """Check Python version"""
    print("\n📍 Checking Python Version...")
    version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    print(f"✓ Python {version}")
    if sys.version_info < (3, 7):
        print("⚠️  Warning: Python 3.7+ recommended")
    return True


def check_packages():
    """Check if required packages are installed"""
    print("\n📍 Checking Required Packages...")
    
    required_packages = {
        'streamlit': 'Streamlit (Dashboard Framework)',
        'pandas': 'Pandas (Data Processing)',
        'numpy': 'NumPy (Numerical Computing)',
        'sklearn': 'Scikit-learn (Machine Learning)',
        'plotly': 'Plotly (Visualization)',
        'openai': 'OpenAI (AI Integration)',
    }
    
    missing = []
    
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("Run: pip install -r dashboard_requirements.txt")
        return False
    
    return True


def check_data_files():
    """Check if required data files exist"""
    print("\n📍 Checking Data Files...")
    
    required_files = {
        '50_Startups.csv': 'Sales Prediction Data',
        'WA_Fn-UseC_-Telco-Customer-Churn.csv': 'Customer Churn Data',
    }
    
    optional_files = {
        'Boston-house-price-data.csv': 'Boston Housing Data (Optional)',
    }
    
    missing_required = []
    
    for filename, description in required_files.items():
        if os.path.exists(filename):
            size = os.path.getsize(filename) / 1024  # KB
            print(f"✓ {description} ({size:.1f} KB)")
        else:
            print(f"✗ {description} - NOT FOUND")
            missing_required.append(filename)
    
    for filename, description in optional_files.items():
        if os.path.exists(filename):
            size = os.path.getsize(filename) / 1024  # KB
            print(f"✓ {description} ({size:.1f} KB)")
        else:
            print(f"⚠️  {description} - Not found (optional)")
    
    if missing_required:
        print(f"\n⚠️  Missing required files: {', '.join(missing_required)}")
        print("Ensure data files are in the same directory as BusinessDashboard.py")
        return False
    
    return True


def check_streamlit_config():
    """Check Streamlit configuration"""
    print("\n📍 Checking Streamlit Configuration...")
    
    if os.path.exists('.streamlit'):
        print("✓ .streamlit directory exists")
        
        if os.path.exists('.streamlit/secrets.toml'):
            print("✓ secrets.toml found")
            try:
                with open('.streamlit/secrets.toml', 'r') as f:
                    content = f.read()
                    if 'openai_api_key' in content:
                        if 'sk-' in content and 'your-api-key' not in content:
                            print("✓ OpenAI API key configured")
                        else:
                            print("⚠️  OpenAI API key not configured (AI features disabled)")
            except:
                print("⚠️  Error reading secrets.toml")
        else:
            print("⚠️  secrets.toml not found (AI features disabled)")
    else:
        print("⚠️  .streamlit directory not found")
        print("AI features disabled. To enable:")
        print("  1. Create .streamlit directory")
        print("  2. Create secrets.toml file")
        print("  3. Add: openai_api_key = 'sk-your-key'")
    
    return True


def check_api_connectivity():
    """Check API connectivity"""
    print("\n📍 Checking API Connectivity...")
    
    try:
        import socket
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        print("✓ Internet connection available")
        return True
    except:
        print("✗ No internet connection detected")
        return False


def check_openai_api():
    """Check OpenAI API key and connectivity"""
    print("\n📍 Checking OpenAI API...")
    
    try:
        from openai import OpenAI
        
        # Check for API key
        api_key = os.environ.get('OPENAI_API_KEY')
        if not api_key:
            try:
                with open('.streamlit/secrets.toml', 'r') as f:
                    content = f.read()
                    if 'sk-' in content:
                        print("✓ OpenAI API key found in secrets")
                    else:
                        print("⚠️  OpenAI API key not properly configured")
            except:
                print("⚠️  OpenAI API key not found")
                return False
        else:
            print("✓ OpenAI API key found")
        
        return True
    except ImportError:
        print("⚠️  OpenAI package not installed")
        return False


def check_dashboard_file():
    """Check if main dashboard file exists"""
    print("\n📍 Checking Dashboard Files...")
    
    files = {
        'BusinessDashboard.py': 'Main Dashboard',
        'bi_dashboard_utils.py': 'Utility Module',
        'dashboard_requirements.txt': 'Requirements',
        'BI_DASHBOARD_README.md': 'Documentation',
    }
    
    all_exist = True
    
    for filename, description in files.items():
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"✓ {description} ({size} bytes)")
        else:
            print(f"✗ {description} - NOT FOUND")
            all_exist = False
    
    return all_exist


def run_diagnostics():
    """Run diagnostics on data files"""
    print("\n📍 Running Data Diagnostics...")
    
    try:
        import pandas as pd
        
        if os.path.exists('50_Startups.csv'):
            df = pd.read_csv('50_Startups.csv')
            print(f"✓ Startups data: {df.shape[0]} rows, {df.shape[1]} columns")
            print(f"  - Columns: {', '.join(df.columns.tolist())}")
            print(f"  - Missing values: {df.isnull().sum().sum()}")
        
        if os.path.exists('WA_Fn-UseC_-Telco-Customer-Churn.csv'):
            df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')
            print(f"✓ Churn data: {df.shape[0]} rows, {df.shape[1]} columns")
            print(f"  - Columns: {', '.join(df.columns.tolist()[:5])}...")
            print(f"  - Missing values: {df.isnull().sum().sum()}")
        
        return True
    except Exception as e:
        print(f"✗ Error during diagnostics: {e}")
        return False


def print_header():
    """Print header"""
    print("\n" + "=" * 60)
    print("🏥 AI Business Intelligence Dashboard - Health Check")
    print("=" * 60)


def print_footer(all_checks):
    """Print footer with summary"""
    print("\n" + "=" * 60)
    if all_checks:
        print("✓ All checks passed! Dashboard is ready to run.")
        print("\nStart the dashboard with:")
        print("  streamlit run BusinessDashboard.py")
    else:
        print("⚠️  Some checks failed. Please review above.")
        print("\nFor help:")
        print("  1. See QUICKSTART.md for setup instructions")
        print("  2. Check BI_DASHBOARD_README.md for detailed docs")
        print("  3. Ensure all required files are present")
    print("=" * 60 + "\n")


def main():
    """Run all checks"""
    print_header()
    
    checks = [
        ("Python Version", check_python_version()),
        ("Required Packages", check_packages()),
        ("Data Files", check_data_files()),
        ("Streamlit Config", check_streamlit_config()),
        ("Internet Connection", check_api_connectivity()),
        ("OpenAI API", check_openai_api()),
        ("Dashboard Files", check_dashboard_file()),
        ("Data Diagnostics", run_diagnostics()),
    ]
    
    all_passed = all(result for _, result in checks)
    
    print("\n📊 Summary:")
    for name, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {name}")
    
    print_footer(all_passed)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
