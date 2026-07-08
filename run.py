from src.utils.logger import setup_logger
from src.interface.local.simulator import SimulatorGUI

def main():
    """Main entry point for the 8085 simulator"""
    # Setup logging
    setup_logger()
    
    # Create and run the GUI
    app = SimulatorGUI()
    app.run()

if __name__ == "__main__":
    main() 