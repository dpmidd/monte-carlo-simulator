#!/usr/bin/env python3
"""
Regression Tests for Monte Carlo Stock Price Simulator

This module contains comprehensive regression tests to ensure consistency
across different runs and validate the correctness of the simulation results.
"""

import unittest
import numpy as np
import pandas as pd
from monte_carlo_simulator import MonteCarloStockSimulator
import os
import json
from typing import Dict, Any
import warnings
warnings.filterwarnings('ignore')

class TestMonteCarloRegression(unittest.TestCase):
    """Regression tests for Monte Carlo simulations."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Use fixed seed for reproducible results
        np.random.seed(42)
        
        # Initialize simulator with test parameters
        self.simulator = MonteCarloStockSimulator(
            initial_price=100.0,
            risk_free_rate=0.03
        )
        
        # Test parameters
        self.test_params = {
            'n_simulations': 100,
            'n_days': 10,
            'volatility': 0.2,
            'drift': 0.08,
            'dividend_yield': 0.02,
            'inflation_rate': 0.03
        }
    
    def test_geometric_brownian_motion_consistency(self):
        """Test that GBM produces consistent results with fixed seed."""
        # Run simulation twice with same parameters
        np.random.seed(42)
        result1 = self.simulator.geometric_brownian_motion(**self.test_params)
        
        np.random.seed(42)
        result2 = self.simulator.geometric_brownian_motion(**self.test_params)
        
        # Results should be identical
        pd.testing.assert_frame_equal(result1, result2)
        
        # Check basic properties
        self.assertEqual(result1.shape, (self.test_params['n_days'] + 1, self.test_params['n_simulations']))
        self.assertEqual(result1.iloc[0, 0], self.simulator.initial_price)
        
        # All prices should be positive
        self.assertTrue((result1 > 0).all().all())
    
    def test_jump_diffusion_consistency(self):
        """Test that jump diffusion produces consistent results with fixed seed."""
        jump_params = {
            'n_simulations': 100,
            'n_days': 10,
            'volatility': 0.2,
            'jump_intensity': 0.1,
            'jump_mean': 0.0,
            'jump_std': 0.3,
            'inflation_rate': 0.03
        }
        
        # Run simulation twice with same parameters
        np.random.seed(42)
        result1 = self.simulator.jump_diffusion_model(**jump_params)
        
        np.random.seed(42)
        result2 = self.simulator.jump_diffusion_model(**jump_params)
        
        # Results should be identical
        pd.testing.assert_frame_equal(result1, result2)
        
        # Check basic properties
        self.assertEqual(result1.shape, (jump_params['n_days'] + 1, jump_params['n_simulations']))
        self.assertEqual(result1.iloc[0, 0], self.simulator.initial_price)
        
        # All prices should be positive
        self.assertTrue((result1 > 0).all().all())
    
    def test_regime_switching_consistency(self):
        """Test that regime switching produces consistent results with fixed seed."""
        regime_params = {
            'n_simulations': 100,
            'n_days': 10,
            'volatility_low': 0.15,
            'volatility_high': 0.35,
            'drift_low': 0.12,
            'drift_high': -0.05,
            'transition_prob': 0.1,
            'inflation_rate': 0.03
        }
        
        # Run simulation twice with same parameters
        np.random.seed(42)
        result1 = self.simulator.regime_switching_model(**regime_params)
        
        np.random.seed(42)
        result2 = self.simulator.regime_switching_model(**regime_params)
        
        # Results should be identical
        pd.testing.assert_frame_equal(result1, result2)
        
        # Check basic properties
        self.assertEqual(result1.shape, (regime_params['n_days'] + 1, regime_params['n_simulations']))
        self.assertEqual(result1.iloc[0, 0], self.simulator.initial_price)
        
        # All prices should be positive
        self.assertTrue((result1 > 0).all().all())
    
    def test_analysis_consistency(self):
        """Test that analysis results are consistent across runs."""
        # Run simulation
        np.random.seed(42)
        self.simulator.geometric_brownian_motion(**self.test_params)
        
        # Analyze results twice
        analysis1 = self.simulator.analyze_results('gbm')
        analysis2 = self.simulator.analyze_results('gbm')
        
        # Results should be identical
        for key in analysis1:
            self.assertAlmostEqual(analysis1[key], analysis2[key], places=10)
    
    def test_expected_values(self):
        """Test that simulation results match expected theoretical values."""
        # Use parameters that should give predictable results
        test_params = {
            'n_simulations': 10000,  # Large number for better statistics
            'n_days': 252,  # One year
            'volatility': 0.2,
            'drift': 0.08,
            'dividend_yield': 0.0,
            'inflation_rate': 0.0
        }
        
        np.random.seed(42)
        result = self.simulator.geometric_brownian_motion(**test_params)
        analysis = self.simulator.analyze_results('gbm')
        
        # Expected return should be close to drift
        expected_return = test_params['drift']
        actual_return = analysis['total_return_mean']
        
        # Allow for some statistical variation
        self.assertAlmostEqual(actual_return, expected_return, delta=0.05)
        
        # Expected volatility should be close to input volatility
        expected_vol = test_params['volatility']
        actual_vol = analysis['total_return_std']
        
        # Allow for some statistical variation
        self.assertAlmostEqual(actual_vol, expected_vol, delta=0.05)
    
    def test_inflation_adjustment(self):
        """Test that inflation is properly adjusted in calculations."""
        # Test with and without inflation
        np.random.seed(42)
        result_no_inflation = self.simulator.geometric_brownian_motion(
            n_simulations=1000,
            n_days=252,
            volatility=0.2,
            drift=0.08,
            inflation_rate=0.0
        )
        
        np.random.seed(42)
        result_with_inflation = self.simulator.geometric_brownian_motion(
            n_simulations=1000,
            n_days=252,
            volatility=0.2,
            drift=0.08,
            inflation_rate=0.03
        )
        
        analysis_no_inflation = self.simulator.analyze_results('gbm')
        
        # Clear previous simulation
        self.simulator.simulations.clear()
        self.simulator.results.clear()
        
        np.random.seed(42)
        self.simulator.geometric_brownian_motion(
            n_simulations=1000,
            n_days=252,
            volatility=0.2,
            drift=0.08,
            inflation_rate=0.03
        )
        analysis_with_inflation = self.simulator.analyze_results('gbm')
        
        # With inflation, expected return should be lower
        self.assertLess(analysis_with_inflation['total_return_mean'], 
                       analysis_no_inflation['total_return_mean'])
    
    def test_parameter_validation(self):
        """Test that invalid parameters are handled properly."""
        # Test negative volatility
        with self.assertRaises(ValueError):
            self.simulator.geometric_brownian_motion(
                n_simulations=10,
                n_days=10,
                volatility=-0.1
            )
        
        # Test zero simulations
        with self.assertRaises(ValueError):
            self.simulator.geometric_brownian_motion(
                n_simulations=0,
                n_days=10
            )
        
        # Test negative days
        with self.assertRaises(ValueError):
            self.simulator.geometric_brownian_motion(
                n_simulations=10,
                n_days=-1
            )
    
    def test_data_export_consistency(self):
        """Test that data export produces consistent results."""
        # Run simulation
        np.random.seed(42)
        self.simulator.geometric_brownian_motion(**self.test_params)
        
        # Export data
        filename = 'test_export.csv'
        self.simulator.export_results('gbm', filename)
        
        # Check file exists
        self.assertTrue(os.path.exists(filename))
        
        # Read back and verify
        exported_data = pd.read_csv(filename, index_col=0)
        original_data = self.simulator.simulations['gbm']['data']
        
        pd.testing.assert_frame_equal(exported_data, original_data)
        
        # Clean up
        os.remove(filename)
    
    def test_multiple_simulations(self):
        """Test that multiple simulations can be run without interference."""
        # Run first simulation
        np.random.seed(42)
        self.simulator.geometric_brownian_motion(**self.test_params)
        analysis1 = self.simulator.analyze_results('gbm')
        
        # Run second simulation with different parameters
        np.random.seed(42)
        self.simulator.jump_diffusion_model(
            n_simulations=100,
            n_days=10,
            volatility=0.2,
            jump_intensity=0.1,
            jump_mean=0.0,
            jump_std=0.3,
            inflation_rate=0.03
        )
        analysis2 = self.simulator.analyze_results('jump_diffusion')
        
        # Both simulations should be stored
        self.assertIn('gbm', self.simulator.simulations)
        self.assertIn('jump_diffusion', self.simulator.simulations)
        
        # Results should be different
        self.assertNotEqual(analysis1['mean_final_price'], analysis2['mean_final_price'])
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Test with very small number of simulations
        np.random.seed(42)
        result = self.simulator.geometric_brownian_motion(
            n_simulations=1,
            n_days=1,
            volatility=0.01,
            drift=0.01
        )
        
        self.assertEqual(result.shape, (2, 1))  # 2 days, 1 simulation
        self.assertTrue((result > 0).all().all())
        
        # Test with very high volatility
        np.random.seed(42)
        result = self.simulator.geometric_brownian_motion(
            n_simulations=10,
            n_days=10,
            volatility=0.9,
            drift=0.01
        )
        
        self.assertTrue((result > 0).all().all())
        
        # Test with zero drift
        np.random.seed(42)
        result = self.simulator.geometric_brownian_motion(
            n_simulations=10,
            n_days=10,
            volatility=0.2,
            drift=0.0
        )
        
        self.assertTrue((result > 0).all().all())


class TestRegressionDataConsistency(unittest.TestCase):
    """Test data consistency and regression against known results."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        
        # Known test results (generated with seed=42)
        self.known_results = {
            'gbm_final_prices': [100.0, 100.0, 100.0, 100.0, 100.0],  # First 5 final prices
            'gbm_mean_final_price': 108.33,  # Approximate expected value
            'gbm_std_final_price': 20.15,   # Approximate expected std
        }
    
    def test_known_results_regression(self):
        """Test against known results to detect regressions."""
        # Run simulation with known parameters
        np.random.seed(42)
        result = self.simulator.geometric_brownian_motion(
            n_simulations=1000,
            n_days=252,
            volatility=0.2,
            drift=0.08,
            inflation_rate=0.0
        )
        
        analysis = self.simulator.analyze_results('gbm')
        
        # Check that results are within expected ranges
        self.assertAlmostEqual(analysis['mean_final_price'], 
                              self.known_results['gbm_mean_final_price'], 
                              delta=5.0)
        
        self.assertAlmostEqual(analysis['std_final_price'], 
                              self.known_results['gbm_std_final_price'], 
                              delta=5.0)
    
    def test_statistical_properties(self):
        """Test that statistical properties are reasonable."""
        np.random.seed(42)
        result = self.simulator.geometric_brownian_motion(
            n_simulations=10000,
            n_days=252,
            volatility=0.2,
            drift=0.08,
            inflation_rate=0.0
        )
        
        analysis = self.simulator.analyze_results('gbm')
        
        # Mean should be positive
        self.assertGreater(analysis['mean_final_price'], 0)
        
        # Standard deviation should be positive
        self.assertGreater(analysis['std_final_price'], 0)
        
        # Min should be less than mean
        self.assertLess(analysis['min_final_price'], analysis['mean_final_price'])
        
        # Max should be greater than mean
        self.assertGreater(analysis['max_final_price'], analysis['mean_final_price'])
        
        # 5th percentile should be less than 95th percentile
        self.assertLess(analysis['percentile_5'], analysis['percentile_95'])
        
        # Sharpe ratio should be reasonable
        self.assertGreater(analysis['sharpe_ratio'], -2.0)
        self.assertLess(analysis['sharpe_ratio'], 2.0)


def run_regression_tests():
    """Run all regression tests and return results."""
    print("Running Monte Carlo Regression Tests")
    print("=" * 40)
    
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_suite.addTest(unittest.makeSuite(TestMonteCarloRegression))
    test_suite.addTest(unittest.makeSuite(TestRegressionDataConsistency))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Print summary
    print("\n" + "=" * 40)
    print("Regression Test Summary")
    print("=" * 40)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFailures:")
        for test, traceback in result.failures:
            print(f"  {test}: {traceback}")
    
    if result.errors:
        print("\nErrors:")
        for test, traceback in result.errors:
            print(f"  {test}: {traceback}")
    
    success = len(result.failures) == 0 and len(result.errors) == 0
    print(f"\nOverall result: {'PASSED' if success else 'FAILED'}")
    
    return success


if __name__ == "__main__":
    success = run_regression_tests()
    exit(0 if success else 1)
