#!/usr/bin/env python3
"""
Test script for the Monte Carlo Stock Price Simulator

This script tests the basic functionality without requiring all dependencies.
"""

def test_imports():
    """Test if all required packages can be imported."""
    try:
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt
        import seaborn as sns
        print("✓ All required packages are available")
        return True
    except ImportError as e:
        print(f"✗ Missing package: {e}")
        print("Please install requirements: pip install -r requirements.txt")
        return False

def test_simulator_creation():
    """Test if the simulator can be created."""
    try:
        from monte_carlo_simulator import MonteCarloStockSimulator
        simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        print("✓ Simulator created successfully")
        return True
    except Exception as e:
        print(f"✗ Error creating simulator: {e}")
        return False

def test_basic_simulation():
    """Test a basic simulation."""
    try:
        from monte_carlo_simulator import MonteCarloStockSimulator
        simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        
        # Run a small simulation
        results = simulator.geometric_brownian_motion(
            n_simulations=10,  # Small number for testing
            n_days=10,
            volatility=0.2,
            drift=0.08,
            inflation_rate=0.02
        )
        
        print(f"✓ Basic simulation completed: {results.shape[0]} days, {results.shape[1]} paths")
        return True
    except Exception as e:
        print(f"✗ Error running simulation: {e}")
        return False

def main():
    """Run all tests."""
    print("Testing Monte Carlo Stock Price Simulator")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_simulator_creation,
        test_basic_simulation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("✓ All tests passed! The simulator is ready to use.")
    else:
        print("✗ Some tests failed. Please check the error messages above.")

if __name__ == "__main__":
    main()
