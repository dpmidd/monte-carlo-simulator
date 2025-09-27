#!/usr/bin/env python3
"""
Test Runner for Monte Carlo Stock Price Simulator

This script runs all tests and provides comprehensive reporting.
"""

import sys
import os
import subprocess
import time
from datetime import datetime
from test_config import TestConfig, create_baseline_results
from test_regression import run_regression_tests

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("Checking dependencies...")
    
    required_packages = ['numpy', 'pandas', 'matplotlib', 'seaborn', 'scipy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\nMissing packages: {', '.join(missing_packages)}")
        print("Please install them with: pip install -r requirements.txt")
        return False
    
    print("  All dependencies are available!")
    return True

def run_unit_tests():
    """Run unit tests."""
    print("\n" + "="*50)
    print("Running Unit Tests")
    print("="*50)
    
    try:
        # Run the regression tests
        success = run_regression_tests()
        return success
    except Exception as e:
        print(f"Error running unit tests: {e}")
        return False

def run_consistency_tests():
    """Run consistency tests to ensure reproducible results."""
    print("\n" + "="*50)
    print("Running Consistency Tests")
    print("="*50)
    
    try:
        from monte_carlo_simulator import MonteCarloStockSimulator
        import numpy as np
        
        # Test 1: Same seed produces same results
        print("Test 1: Seed consistency...")
        simulator1 = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        simulator2 = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        
        # Run with same seed
        np.random.seed(42)
        result1 = simulator1.geometric_brownian_motion(n_simulations=100, n_days=10, volatility=0.2)
        
        np.random.seed(42)
        result2 = simulator2.geometric_brownian_motion(n_simulations=100, n_days=10, volatility=0.2)
        
        # Results should be identical
        if result1.equals(result2):
            print("  ✓ Seed consistency test passed")
        else:
            print("  ✗ Seed consistency test failed")
            return False
        
        # Test 2: Different seeds produce different results
        print("Test 2: Different seed produces different results...")
        np.random.seed(42)
        result1 = simulator1.geometric_brownian_motion(n_simulations=100, n_days=10, volatility=0.2)
        
        np.random.seed(123)
        result2 = simulator2.geometric_brownian_motion(n_simulations=100, n_days=10, volatility=0.2)
        
        # Results should be different
        if not result1.equals(result2):
            print("  ✓ Different seed test passed")
        else:
            print("  ✗ Different seed test failed")
            return False
        
        # Test 3: Analysis consistency
        print("Test 3: Analysis consistency...")
        analysis1 = simulator1.analyze_results('gbm')
        analysis2 = simulator1.analyze_results('gbm')
        
        # Same analysis should produce same results
        if analysis1 == analysis2:
            print("  ✓ Analysis consistency test passed")
        else:
            print("  ✗ Analysis consistency test failed")
            return False
        
        print("  All consistency tests passed!")
        return True
        
    except Exception as e:
        print(f"Error running consistency tests: {e}")
        return False

def run_performance_tests():
    """Run performance tests."""
    print("\n" + "="*50)
    print("Running Performance Tests")
    print("="*50)
    
    try:
        from monte_carlo_simulator import MonteCarloStockSimulator
        import time
        
        simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        
        # Test performance with different simulation sizes
        test_cases = [
            (100, 10, "Small simulation"),
            (1000, 100, "Medium simulation"),
            (5000, 252, "Large simulation")
        ]
        
        for n_sim, n_days, description in test_cases:
            print(f"  {description} ({n_sim} simulations, {n_days} days)...")
            
            start_time = time.time()
            result = simulator.geometric_brownian_motion(
                n_simulations=n_sim,
                n_days=n_days,
                volatility=0.2,
                drift=0.08
            )
            end_time = time.time()
            
            duration = end_time - start_time
            print(f"    Completed in {duration:.2f} seconds")
            
            # Check that results are reasonable
            if result.shape[0] == n_days + 1 and result.shape[1] == n_sim:
                print(f"    ✓ Shape correct: {result.shape}")
            else:
                print(f"    ✗ Shape incorrect: {result.shape}")
                return False
        
        print("  All performance tests passed!")
        return True
        
    except Exception as e:
        print(f"Error running performance tests: {e}")
        return False

def run_baseline_comparison():
    """Run baseline comparison tests."""
    print("\n" + "="*50)
    print("Running Baseline Comparison Tests")
    print("="*50)
    
    try:
        # Create baseline results if they don't exist
        if not os.path.exists('baseline_results.json'):
            print("  Creating baseline results...")
            create_baseline_results()
        
        # Load baseline results
        baseline_results = TestConfig.load_test_results('baseline_results.json')
        
        if not baseline_results:
            print("  ✗ Could not load baseline results")
            return False
        
        print("  ✓ Baseline results loaded")
        
        # Run current tests and compare
        from monte_carlo_simulator import MonteCarloStockSimulator
        
        TestConfig.set_random_seed()
        simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        
        # Test GBM
        print("  Testing GBM against baseline...")
        gbm_result = simulator.geometric_brownian_motion(**TestConfig.get_test_params())
        gbm_analysis = simulator.analyze_results('gbm')
        
        match, differences = TestConfig.compare_results(
            gbm_analysis, 
            baseline_results['gbm']
        )
        
        if match:
            print("    ✓ GBM results match baseline")
        else:
            print("    ✗ GBM results differ from baseline:")
            for key, diff in differences.items():
                print(f"      {key}: {diff}")
            return False
        
        print("  ✓ All baseline comparison tests passed!")
        return True
        
    except Exception as e:
        print(f"Error running baseline comparison tests: {e}")
        return False

def generate_test_report(results):
    """Generate a comprehensive test report."""
    print("\n" + "="*60)
    print("TEST REPORT")
    print("="*60)
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    failed_tests = total_tests - passed_tests
    
    print(f"Total test suites: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {failed_tests}")
    print(f"Success rate: {(passed_tests/total_tests)*100:.1f}%")
    
    print("\nDetailed Results:")
    for test_name, result in results.items():
        status = "PASSED" if result else "FAILED"
        print(f"  {test_name}: {status}")
    
    # Overall result
    overall_success = failed_tests == 0
    print(f"\nOverall Result: {'PASSED' if overall_success else 'FAILED'}")
    
    return overall_success

def main():
    """Main test runner function."""
    print("Monte Carlo Stock Price Simulator - Test Suite")
    print("=" * 55)
    print(f"Test run started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Check dependencies first
    if not check_dependencies():
        print("\nCannot run tests without required dependencies.")
        return False
    
    # Run all test suites
    test_results = {}
    
    # Unit tests
    test_results['Unit Tests'] = run_unit_tests()
    
    # Consistency tests
    test_results['Consistency Tests'] = run_consistency_tests()
    
    # Performance tests
    test_results['Performance Tests'] = run_performance_tests()
    
    # Baseline comparison tests
    test_results['Baseline Comparison'] = run_baseline_comparison()
    
    # Generate report
    overall_success = generate_test_report(test_results)
    
    print(f"\nTest run completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return overall_success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
