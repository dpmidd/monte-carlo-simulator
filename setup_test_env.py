#!/usr/bin/env python3
"""
Test Environment Setup Script

This script sets up the test environment and creates baseline results
for regression testing.
"""

import os
import sys
import subprocess
import json
from datetime import datetime
from test_config import TestConfig, create_baseline_results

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

def install_dependencies():
    """Install required dependencies."""
    print("\nInstalling dependencies...")
    
    try:
        # Install basic requirements
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True, text=True)
        print("✓ Basic dependencies installed")
        
        # Install test dependencies
        test_deps = ["pytest", "pytest-cov", "pytest-mock", "pytest-xdist"]
        for dep in test_deps:
            try:
                subprocess.run([sys.executable, "-m", "pip", "install", dep], 
                              check=True, capture_output=True, text=True)
                print(f"✓ {dep} installed")
            except subprocess.CalledProcessError:
                print(f"⚠ {dep} installation failed (optional)")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False

def create_test_directories():
    """Create necessary test directories."""
    print("\nCreating test directories...")
    
    directories = [
        ".github/workflows",
        "test_results",
        "test_data",
        "logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")

def create_baseline_data():
    """Create baseline data for regression testing."""
    print("\nCreating baseline data...")
    
    try:
        baseline_results = create_baseline_results()
        print("✓ Baseline results created")
        
        # Save test configuration
        config = {
            "test_environment": {
                "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
                "platform": sys.platform,
                "created_at": datetime.now().isoformat()
            },
            "test_parameters": TestConfig.get_test_params(),
            "expected_results": TestConfig.EXPECTED_RESULTS
        }
        
        with open("test_config.json", "w") as f:
            json.dump(config, f, indent=2)
        
        print("✓ Test configuration saved")
        return True
        
    except Exception as e:
        print(f"✗ Failed to create baseline data: {e}")
        return False

def run_initial_tests():
    """Run initial tests to verify setup."""
    print("\nRunning initial tests...")
    
    try:
        # Run basic import test
        subprocess.run([sys.executable, "test_simulator.py"], 
                      check=True, capture_output=True, text=True)
        print("✓ Basic import tests passed")
        
        # Run regression tests
        subprocess.run([sys.executable, "test_regression.py"], 
                      check=True, capture_output=True, text=True)
        print("✓ Regression tests passed")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Initial tests failed: {e}")
        return False

def create_test_runner_script():
    """Create a test runner script for easy execution."""
    print("\nCreating test runner script...")
    
    runner_script = """#!/usr/bin/env python3
\"\"\"
Test Runner Script

This script provides easy access to run different types of tests.
\"\"\"

import sys
import subprocess
import argparse

def run_tests(test_type="all"):
    \"\"\"Run specified type of tests.\"\"\"
    if test_type == "all":
        subprocess.run([sys.executable, "run_tests.py"])
    elif test_type == "unit":
        subprocess.run([sys.executable, "test_regression.py"])
    elif test_type == "pytest":
        subprocess.run([sys.executable, "-m", "pytest", "test_pytest.py", "-v"])
    elif test_type == "quick":
        subprocess.run([sys.executable, "test_simulator.py"])
    else:
        print(f"Unknown test type: {test_type}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Monte Carlo tests")
    parser.add_argument("--type", choices=["all", "unit", "pytest", "quick"], 
                       default="all", help="Type of tests to run")
    
    args = parser.parse_args()
    run_tests(args.type)
"""
    
    with open("run_tests_simple.py", "w") as f:
        f.write(runner_script)
    
    # Make it executable
    os.chmod("run_tests_simple.py", 0o755)
    print("✓ Test runner script created")

def create_test_documentation():
    """Create test documentation."""
    print("\nCreating test documentation...")
    
    test_docs = """# Test Documentation

## Test Suite Overview

This project includes a comprehensive test suite to ensure the reliability
and consistency of the Monte Carlo Stock Price Simulator.

## Test Types

### 1. Unit Tests (`test_regression.py`)
- Test individual components and functions
- Verify basic functionality
- Check parameter validation
- Test edge cases

### 2. Regression Tests (`test_regression.py`)
- Ensure consistency across different runs
- Detect regressions in functionality
- Validate against known results
- Test with fixed random seeds

### 3. Pytest Tests (`test_pytest.py`)
- Comprehensive test suite using pytest framework
- Organized test classes and fixtures
- Performance and memory usage tests
- Statistical property validation

### 4. Integration Tests (`run_tests.py`)
- End-to-end testing
- Cross-component functionality
- Real-world scenario testing

## Running Tests

### Quick Start
```bash
# Run all tests
python run_tests.py

# Run specific test types
python run_tests_simple.py --type unit
python run_tests_simple.py --type pytest
python run_tests_simple.py --type quick
```

### Using Make
```bash
# Run all tests
make test

# Run specific test types
make test-unit
make test-consistency
make test-performance
```

### Using Pytest Directly
```bash
# Run all pytest tests
pytest test_pytest.py -v

# Run specific test classes
pytest test_pytest.py::TestMonteCarloSimulator -v

# Run with coverage
pytest test_pytest.py --cov=monte_carlo_simulator
```

## Test Configuration

Test parameters and expected results are defined in `test_config.py`:

- **Random Seed**: Fixed at 42 for reproducibility
- **Test Parameters**: Standardized test scenarios
- **Expected Results**: Baseline values for regression testing
- **Tolerances**: Acceptable ranges for statistical tests

## Baseline Results

Baseline results are stored in `baseline_results.json` and are used for
regression testing. These are created automatically during setup.

## Continuous Integration

Tests are automatically run on:
- Push to main/develop branches
- Pull requests
- Multiple Python versions (3.8, 3.9, 3.10, 3.11)

## Test Environment

The test environment is set up using `setup_test_env.py` which:
- Checks Python version compatibility
- Installs required dependencies
- Creates necessary directories
- Generates baseline test data
- Runs initial validation tests

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **Test Failures**: Check that baseline results exist
   ```bash
   python test_config.py
   ```

3. **Memory Issues**: Reduce test parameters in `test_config.py`

4. **Timeout Issues**: Increase timeout values in test configuration

### Getting Help

- Check test output for specific error messages
- Review test configuration in `test_config.py`
- Ensure Python version compatibility
- Verify all dependencies are installed
"""
    
    with open("TEST_DOCS.md", "w") as f:
        f.write(test_docs)
    
    print("✓ Test documentation created")

def main():
    """Main setup function."""
    print("Monte Carlo Stock Price Simulator - Test Environment Setup")
    print("=" * 60)
    print(f"Setup started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    success = True
    
    # Check Python version
    if not check_python_version():
        success = False
    
    # Install dependencies
    if not install_dependencies():
        success = False
    
    # Create directories
    create_test_directories()
    
    # Create baseline data
    if not create_baseline_data():
        success = False
    
    # Run initial tests
    if not run_initial_tests():
        success = False
    
    # Create test runner script
    create_test_runner_script()
    
    # Create documentation
    create_test_documentation()
    
    print("\n" + "=" * 60)
    print("Test Environment Setup Summary")
    print("=" * 60)
    
    if success:
        print("✓ Test environment setup completed successfully!")
        print("\nYou can now run tests using:")
        print("  python run_tests.py              # Run all tests")
        print("  python run_tests_simple.py       # Simple test runner")
        print("  make test                        # Using Makefile")
        print("  pytest test_pytest.py -v        # Using pytest directly")
    else:
        print("✗ Test environment setup completed with errors.")
        print("Please check the error messages above and fix any issues.")
    
    print(f"\nSetup completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
