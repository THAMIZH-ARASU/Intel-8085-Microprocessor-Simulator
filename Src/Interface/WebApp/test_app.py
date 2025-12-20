#!/usr/bin/env python3
"""
Test script for the Flask web application
"""

import requests
import time
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

def test_flask_app():
    """Test if the Flask app is running and responding"""
    try:
        # Test the main page
        response = requests.get('http://localhost:5000/', timeout=5)
        if response.status_code == 200:
            print("✅ Flask app is running successfully!")
            print(f"Response length: {len(response.text)} characters")
            return True
        else:
            print(f"❌ Flask app returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Flask app. Is it running?")
        return False
    except Exception as e:
        print(f"❌ Error testing Flask app: {e}")
        return False

def test_api_endpoints():
    """Test API endpoints"""
    try:
        # Test state endpoint
        response = requests.get('http://localhost:5000/api/state', timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ API state endpoint working")
                return True
            else:
                print("❌ API state endpoint returned error")
                return False
        else:
            print(f"❌ API state endpoint returned status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing API endpoints: {e}")
        return False

if __name__ == '__main__':
    print("Testing 8085 Simulator Web Application...")
    print("Make sure the Flask app is running on http://localhost:5000")
    
    # Wait a moment for the app to start
    time.sleep(2)
    
    # Test the app
    if test_flask_app() and test_api_endpoints():
        print("\n🎉 All tests passed! The web application is working correctly.")
    else:
        print("\n❌ Some tests failed. Check the Flask app logs for errors.")
        sys.exit(1) 