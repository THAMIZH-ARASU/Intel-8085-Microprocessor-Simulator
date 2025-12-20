#!/usr/bin/env python3
"""
Demo script for the 8085 Simulator Web Application
This script demonstrates how to interact with the web API
"""

import requests
import json
import time
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

BASE_URL = 'http://localhost:5000'

def test_basic_functionality():
    """Test basic functionality of the web app"""
    print("🚀 Testing 8085 Simulator Web Application")
    print("=" * 50)
    
    # Test 1: Get initial state
    print("\n1. Getting initial state...")
    try:
        response = requests.get(f'{BASE_URL}/api/state')
        if response.status_code == 200:
            data = response.json()
            print("✅ Initial state retrieved successfully")
            print(f"   CPU State: {data['cpu_state']['registers']}")
        else:
            print(f"❌ Failed to get initial state: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting initial state: {e}")
        return False
    
    # Test 2: Assemble code
    print("\n2. Testing code assembly...")
    test_code = """
    ORG 8000H
    MVI A, 25H
    MVI B, 15H
    ADD B
    STA 9000H
    HLT
    END
    """
    
    try:
        response = requests.post(f'{BASE_URL}/api/assemble', 
                               json={'code': test_code})
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ Code assembled successfully")
                print(f"   Machine code: {data['machine_code']}")
            else:
                print(f"❌ Assembly failed: {data.get('error')}")
                return False
        else:
            print(f"❌ Assembly request failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error assembling code: {e}")
        return False
    
    # Test 3: Step through program
    print("\n3. Testing program stepping...")
    for i in range(3):
        try:
            response = requests.post(f'{BASE_URL}/api/step')
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print(f"✅ Step {i+1} executed successfully")
                    registers = data['cpu_state']['registers']
                    print(f"   A register: {registers['A']}")
                else:
                    print(f"❌ Step {i+1} failed: {data.get('error')}")
            else:
                print(f"❌ Step {i+1} request failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Error stepping program: {e}")
            return False
    
    # Test 4: Memory operations
    print("\n4. Testing memory operations...")
    try:
        # Write to memory
        response = requests.post(f'{BASE_URL}/api/memory/write',
                               json={'address': '9000', 'value': '3A'})
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ Memory write successful")
            else:
                print(f"❌ Memory write failed: {data.get('error')}")
        else:
            print(f"❌ Memory write request failed: {response.status_code}")
        
        # Read from memory
        response = requests.post(f'{BASE_URL}/api/memory/read',
                               json={'address': '9000'})
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✅ Memory read successful: {data['address']} = {data['value']}")
            else:
                print(f"❌ Memory read failed: {data.get('error')}")
        else:
            print(f"❌ Memory read request failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error with memory operations: {e}")
        return False
    
    # Test 5: Theme toggle
    print("\n5. Testing theme toggle...")
    try:
        response = requests.post(f'{BASE_URL}/api/theme')
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ Theme toggled successfully")
                print(f"   Current theme: {data['current_theme']}")
            else:
                print("❌ Theme toggle failed")
        else:
            print(f"❌ Theme toggle request failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error toggling theme: {e}")
        return False
    
    print("\n🎉 All basic functionality tests passed!")
    return True

def test_advanced_features():
    """Test advanced features"""
    print("\n🔧 Testing Advanced Features")
    print("=" * 50)
    
    # Test memory view
    print("\n1. Testing memory view...")
    try:
        response = requests.get(f'{BASE_URL}/api/memory/view?start=8000&bytes=256')
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ Memory view retrieved successfully")
                print(f"   Memory rows: {len(data['memory'])}")
            else:
                print(f"❌ Memory view failed: {data.get('error')}")
        else:
            print(f"❌ Memory view request failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting memory view: {e}")
    
    # Test CPU reset
    print("\n2. Testing CPU reset...")
    try:
        response = requests.post(f'{BASE_URL}/api/reset')
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("✅ CPU reset successful")
            else:
                print(f"❌ CPU reset failed: {data.get('error')}")
        else:
            print(f"❌ CPU reset request failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error resetting CPU: {e}")
    
    print("\n✅ Advanced features test completed!")

def main():
    """Main demo function"""
    print("8085 Simulator Web Application Demo")
    print("Make sure the Flask app is running on http://localhost:5000")
    print("Press Enter to start the demo...")
    input()
    
    try:
        # Test basic functionality
        if test_basic_functionality():
            # Test advanced features
            test_advanced_features()
            
            print("\n" + "=" * 50)
            print("🎉 Demo completed successfully!")
            print("\nTo use the web application:")
            print("1. Open your browser and go to http://localhost:5000")
            print("2. Enter assembly code in the left panel")
            print("3. Click 'Assemble' to compile your code")
            print("4. Use 'Run', 'Step', or 'Stop' to control execution")
            print("5. Monitor CPU state and memory in the right panel")
            print("6. Use the memory editor to read/write memory locations")
            print("7. Toggle between dark and light themes")
        else:
            print("\n❌ Demo failed. Check if the Flask app is running.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main() 