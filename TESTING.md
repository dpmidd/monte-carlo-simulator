# Testing Documentation

This document provides comprehensive information about the testing framework for the Monte Carlo Stock Price Simulator.

## Overview

The project includes a robust testing framework with multiple test types, automated CI/CD, and comprehensive regression testing to ensure consistency and reliability.

## Test Architecture

### Test Files Structure
```
monte-carlo/
├── test_regression.py          # Comprehensive regression tests
├── test_pytest.py             # Pytest-based test suite
├── test_simulator.py          # Basic functionality tests
├── test_config.py             # Test configuration and utilities
├── run_tests.py               # Complete test suite runner
├── setup_test_env.py          # Test environment setup
├── test_summary.py            # Test summary and validation
├── pytest.ini                # Pytest configuration
├── Makefile                   # Easy test execution
└── .github/workflows/ci.yml   # GitHub Actions CI
```

### Test Categories

1. **Unit Tests**: Test individual components and functions
2. **Regression Tests**: Ensure consistency across different runs
3. **Performance Tests**: Validate speed and memory usage
4. **Integration Tests**: End-to-end functionality testing
5. **Statistical Tests**: Mathematical property validation

## Quick Start

### 1. Set Up Test Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Set up test environment
python setup_test_env.py

# Run all tests
python run_tests.py
```

### 2. Using Make Commands
```bash
# Run all tests
make test

# Run specific test types
make test-unit
make test-consistency
make test-performance
make test-baseline

# Clean up
make clean
```

### 3. Using Pytest Directly
```bash
# Run all pytest tests
pytest test_pytest.py -v

# Run specific test classes
pytest test_pytest.py::TestMonteCarloSimulator -v

# Run with coverage
pytest test_pytest.py --cov=monte_carlo_simulator
```

## Test Configuration

### Random Seed Management
All tests use a fixed random seed (42) for reproducibility:
```python
# In test_config.py
RANDOM_SEED = 42

# Set seed before each test
np.random.seed(TestConfig.RANDOM_SEED)
```

### Test Parameters
Standardized test parameters are defined in `test_config.py`:
```python
TEST_PARAMS = {
    'n_simulations': 1000,
    'n_days': 252,
    'volatility': 0.2,
    'drift': 0.08,
    'dividend_yield': 0.02,
    'inflation_rate': 0.03
}
```

### Expected Results
Baseline results for regression testing:
```python
EXPECTED_RESULTS = {
    'gbm': {
        'mean_final_price': 108.33,
        'std_final_price': 20.15,
        # ... more results
    }
}
```

## Test Types Explained

### 1. Regression Tests (`test_regression.py`)

**Purpose**: Ensure consistency across different runs and detect regressions.

**Key Features**:
- Fixed random seed for reproducibility
- Comparison against known baseline results
- Statistical property validation
- Edge case testing

**Example**:
```python
def test_geometric_brownian_motion_consistency(self):
    """Test that GBM produces consistent results with fixed seed."""
    # Run simulation twice with same parameters
    np.random.seed(42)
    result1 = simulator.geometric_brownian_motion(**test_params)
    
    np.random.seed(42)
    result2 = simulator.geometric_brownian_motion(**test_params)
    
    # Results should be identical
    pd.testing.assert_frame_equal(result1, result2)
```

### 2. Pytest Tests (`test_pytest.py`)

**Purpose**: Comprehensive test suite using pytest framework.

**Key Features**:
- Organized test classes and fixtures
- Performance and memory usage tests
- Statistical property validation
- Parameterized tests

**Example**:
```python
@pytest.fixture
def simulator():
    """Create a simulator instance for testing."""
    return MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)

def test_geometric_brownian_motion_basic(self, simulator, test_params, random_seed):
    """Test basic GBM functionality."""
    result = simulator.geometric_brownian_motion(**test_params)
    
    # Check shape
    assert result.shape == (test_params['n_days'] + 1, test_params['n_simulations'])
    
    # Check all prices are positive
    assert (result > 0).all().all()
```

### 3. Performance Tests

**Purpose**: Validate speed and memory usage.

**Key Features**:
- Execution time validation
- Memory usage monitoring
- Scalability testing

**Example**:
```python
def test_simulation_speed(self, simulator, random_seed):
    """Test that simulations complete in reasonable time."""
    import time
    
    start_time = time.time()
    simulator.geometric_brownian_motion(**test_params)
    end_time = time.time()
    
    duration = end_time - start_time
    assert duration < 5.0  # Should complete in less than 5 seconds
```

## Continuous Integration

### GitHub Actions Workflow

The project includes a comprehensive CI/CD pipeline:

**Triggers**:
- Push to main/develop branches
- Pull requests

**Test Matrix**:
- Python versions: 3.8, 3.9, 3.10, 3.11
- Operating system: Ubuntu latest

**Test Types**:
- Unit tests
- Consistency tests
- Performance tests
- Baseline comparison tests
- Linting and code formatting

### Workflow Steps

1. **Checkout code**
2. **Set up Python environment**
3. **Install dependencies**
4. **Run unit tests**
5. **Run consistency tests**
6. **Run performance tests**
7. **Run baseline comparison tests**
8. **Test demo and example scripts**
9. **Lint code**
10. **Check code formatting**

## Test Data Management

### Baseline Results

Baseline results are stored in `baseline_results.json` and are used for regression testing:

```python
# Create baseline results
python test_config.py

# Load baseline results
baseline_results = TestConfig.load_test_results('baseline_results.json')
```

### Test Configuration

Test configuration is stored in `test_config.json`:

```json
{
  "test_environment": {
    "python_version": "3.11.0",
    "platform": "darwin",
    "created_at": "2024-01-01T00:00:00"
  },
  "test_parameters": {
    "n_simulations": 1000,
    "n_days": 252,
    "volatility": 0.2,
    "drift": 0.08,
    "dividend_yield": 0.02,
    "inflation_rate": 0.03
  },
  "expected_results": {
    "gbm": {
      "mean_final_price": 108.33,
      "std_final_price": 20.15
    }
  }
}
```

## Running Tests

### Command Line Options

```bash
# Run all tests
python run_tests.py

# Run specific test types
python -c "from run_tests import run_consistency_tests; run_consistency_tests()"

# Run with verbose output
python -m unittest test_regression -v

# Run pytest with specific options
pytest test_pytest.py -v --tb=short

# Run tests with coverage
pytest test_pytest.py --cov=monte_carlo_simulator
```

### Make Commands

```bash
# Run all tests
make test

# Run specific test types
make test-unit
make test-consistency
make test-performance
make test-baseline

# Development commands
make demo
make interactive
make example

# Cleanup
make clean
make clean-results
```

## Test Validation

### Statistical Validation

Tests validate statistical properties of simulations:

```python
def test_expected_values_gbm(self, simulator, random_seed):
    """Test that GBM results match expected theoretical values."""
    # Expected return should be close to drift
    expected_return = test_params['drift']
    actual_return = analysis['total_return_mean']
    
    # Allow for statistical variation
    assert abs(actual_return - expected_return) < 0.05
```

### Consistency Validation

Tests ensure reproducible results:

```python
def test_seed_reproducibility(self, simulator, random_seed):
    """Test that same seed produces same results."""
    # Run simulation twice with same seed
    np.random.seed(random_seed)
    result1 = simulator.geometric_brownian_motion(**test_params)
    
    np.random.seed(random_seed)
    result2 = simulator.geometric_brownian_motion(**test_params)
    
    # Results should be identical
    pd.testing.assert_frame_equal(result1, result2)
```

## Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   # Solution: Install dependencies
   pip install -r requirements.txt
   ```

2. **Test Failures**
   ```bash
   # Solution: Check baseline results
   python test_config.py
   ```

3. **Memory Issues**
   ```bash
   # Solution: Reduce test parameters in test_config.py
   ```

4. **Timeout Issues**
   ```bash
   # Solution: Increase timeout values in test configuration
   ```

### Debugging

```bash
# Run tests with detailed output
pytest test_pytest.py -v --tb=long

# Run specific test with debugging
pytest test_pytest.py::TestMonteCarloSimulator::test_geometric_brownian_motion_basic -v -s

# Run tests and save output
python run_tests.py 2>&1 | tee test_output.log
```

## Test Statistics

- **Total test methods**: ~34
- **Test files**: 3 main test files
- **Test categories**: 6 different types
- **Python versions supported**: 3.8, 3.9, 3.10, 3.11
- **CI/CD**: GitHub Actions with automated testing

## Best Practices

1. **Always use fixed random seeds** for reproducible tests
2. **Validate statistical properties** against theoretical expectations
3. **Test edge cases** and boundary conditions
4. **Monitor performance** and memory usage
5. **Maintain baseline results** for regression testing
6. **Use appropriate tolerances** for floating-point comparisons
7. **Clean up test data** after each test run

## Contributing

When adding new tests:

1. Follow the existing test structure
2. Use descriptive test names
3. Include docstrings explaining test purpose
4. Use appropriate fixtures and parameters
5. Add tests for both success and failure cases
6. Update baseline results if needed
7. Ensure tests are deterministic and reproducible

## Conclusion

The testing framework provides comprehensive coverage of the Monte Carlo Stock Price Simulator, ensuring reliability, consistency, and performance. The multi-layered approach with unit tests, regression tests, and performance validation creates a robust foundation for development and maintenance.
