# Makefile for Monte Carlo Stock Price Simulator

.PHONY: help install test test-unit test-consistency test-performance test-baseline test-all clean setup

# Default target
help:
	@echo "Monte Carlo Stock Price Simulator - Available Commands"
	@echo "======================================================"
	@echo ""
	@echo "Setup:"
	@echo "  setup          - Set up the environment and install dependencies"
	@echo "  install        - Install Python dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  test           - Run all tests"
	@echo "  test-unit      - Run unit tests only"
	@echo "  test-consistency - Run consistency tests only"
	@echo "  test-performance - Run performance tests only"
	@echo "  test-baseline  - Run baseline comparison tests only"
	@echo "  test-all       - Run all tests with detailed output"
	@echo ""
	@echo "Development:"
	@echo "  demo           - Run the demo script"
	@echo "  interactive    - Run the interactive simulator"
	@echo "  example        - Run the example usage script"
	@echo ""
	@echo "Cleanup:"
	@echo "  clean          - Clean up generated files"
	@echo "  clean-results  - Clean up test result files"

# Setup environment
setup:
	@echo "Setting up Monte Carlo Stock Price Simulator..."
	@python3 setup.py

# Install dependencies
install:
	@echo "Installing dependencies..."
	@pip3 install -r requirements.txt

# Run all tests
test:
	@echo "Running all tests..."
	@python3 run_tests.py

# Run unit tests only
test-unit:
	@echo "Running unit tests..."
	@python3 test_regression.py

# Run consistency tests only
test-consistency:
	@echo "Running consistency tests..."
	@python3 -c "from run_tests import run_consistency_tests; run_consistency_tests()"

# Run performance tests only
test-performance:
	@echo "Running performance tests..."
	@python3 -c "from run_tests import run_performance_tests; run_performance_tests()"

# Run baseline comparison tests only
test-baseline:
	@echo "Running baseline comparison tests..."
	@python3 -c "from run_tests import run_baseline_comparison; run_baseline_comparison()"

# Run all tests with detailed output
test-all:
	@echo "Running all tests with detailed output..."
	@python3 -m unittest discover -v

# Run demo
demo:
	@echo "Running demo..."
	@python3 demo.py

# Run interactive simulator
interactive:
	@echo "Running interactive simulator..."
	@python3 interactive_simulator.py

# Run example usage
example:
	@echo "Running example usage..."
	@python3 example_usage.py

# Clean up generated files
clean:
	@echo "Cleaning up generated files..."
	@rm -f *.csv
	@rm -f *.json
	@rm -f *.png
	@rm -f *.pdf
	@rm -rf __pycache__
	@rm -rf .pytest_cache
	@find . -name "*.pyc" -delete
	@find . -name "*.pyo" -delete

# Clean up test result files only
clean-results:
	@echo "Cleaning up test result files..."
	@rm -f baseline_results.json
	@rm -f test_results.json
	@rm -f *.csv

# Check Python version
check-python:
	@echo "Checking Python version..."
	@python3 --version
	@echo "Required: Python 3.7+"

# Check dependencies
check-deps:
	@echo "Checking dependencies..."
	@python3 -c "import numpy, pandas, matplotlib, seaborn, scipy; print('All dependencies are available')"

# Create baseline results
create-baseline:
	@echo "Creating baseline results..."
	@python3 test_config.py

# Run specific test with verbose output
test-verbose:
	@echo "Running tests with verbose output..."
	@python3 -m unittest test_regression -v

# Run tests with coverage (if coverage is installed)
test-coverage:
	@echo "Running tests with coverage..."
	@coverage run -m unittest test_regression
	@coverage report
	@coverage html

# Format code (if black is installed)
format:
	@echo "Formatting code..."
	@black *.py

# Lint code (if flake8 is installed)
lint:
	@echo "Linting code..."
	@flake8 *.py

# Full development setup
dev-setup: setup install create-baseline test
	@echo "Development setup completed!"

# CI/CD pipeline
ci: clean install test
	@echo "CI pipeline completed!"
