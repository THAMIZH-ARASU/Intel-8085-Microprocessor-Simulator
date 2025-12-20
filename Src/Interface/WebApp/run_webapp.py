#!/usr/bin/env python3
"""
Startup script for the 8085 Simulator Web Application
"""

import os
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

# Change to the WebApp directory
os.chdir(Path(__file__).parent)

# Import and run the Flask app
from app import app

if __name__ == '__main__':
    print("Starting 8085 Simulator Web Application...")
    print("Open your browser and navigate to: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\nShutting down server...")
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1) 