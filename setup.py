#!/usr/bin/env python3
"""
Setup script for Monte Carlo Stock Price Simulator

This script helps users set up the environment and test the installation.
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"Running: {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed:")
        print(f"  Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} is not compatible")
        print("  Please use Python 3.7 or higher")
        return False

def install_requirements():
    """Install required packages."""
    print("\nInstalling required packages...")
    return run_command("pip install -r requirements.txt", "Package installation")

def test_installation():
    """Test if the installation works."""
    print("\nTesting installation...")
    return run_command("python test_simulator.py", "Installation test")

def main():
    """Main setup function."""
    print("Monte Carlo Stock Price Simulator - Setup")
    print("=" * 45)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\nFailed to install requirements. Please check the error messages above.")
        sys.exit(1)
    
    # Test installation
    if not test_installation():
        print("\nInstallation test failed. Please check the error messages above.")
        sys.exit(1)
    
    print("\n" + "=" * 45)
    print("Setup completed successfully!")
    print("=" * 45)
    print("\nYou can now run the simulator using:")
    print("  python monte_carlo_simulator.py     # Run example scenarios")
    print("  python example_usage.py             # Run detailed examples")
    print("  python interactive_simulator.py     # Interactive mode")
    print("\nFor more information, see README.md")

if __name__ == "__main__":
    main()
