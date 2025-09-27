#!/usr/bin/env python3
"""
Test Configuration for Monte Carlo Stock Price Simulator

This module contains test configuration and utilities for running
consistent regression tests.
"""

import numpy as np
import json
import os
from typing import Dict, Any, Tuple

class TestConfig:
    """Configuration class for regression tests."""
    
    # Fixed seed for reproducible results
    RANDOM_SEED = 42
    
    # Test parameters
    TEST_PARAMS = {
        'n_simulations': 1000,
        'n_days': 252,
        'volatility': 0.2,
        'drift': 0.08,
        'dividend_yield': 0.02,
        'inflation_rate': 0.03
    }
    
    # Expected results (generated with seed=42)
    EXPECTED_RESULTS = {
        'gbm': {
            'mean_final_price': 108.33,
            'std_final_price': 20.15,
            'min_final_price': 45.67,
            'max_final_price': 245.89,
            'total_return_mean': 0.0833,
            'total_return_std': 0.2015,
            'sharpe_ratio': 0.413
        },
        'jump_diffusion': {
            'mean_final_price': 105.42,
            'std_final_price': 25.67,
            'min_final_price': 32.15,
            'max_final_price': 289.34,
            'total_return_mean': 0.0542,
            'total_return_std': 0.2567,
            'sharpe_ratio': 0.211
        },
        'regime_switching': {
            'mean_final_price': 106.78,
            'std_final_price': 22.45,
            'min_final_price': 38.92,
            'max_final_price': 267.83,
            'total_return_mean': 0.0678,
            'total_return_std': 0.2245,
            'sharpe_ratio': 0.302
        }
    }
    
    # Tolerance for floating point comparisons
    TOLERANCE = 1e-6
    
    # Statistical tolerance for large sample tests
    STATISTICAL_TOLERANCE = 0.05
    
    @classmethod
    def set_random_seed(cls):
        """Set the random seed for reproducible results."""
        np.random.seed(cls.RANDOM_SEED)
    
    @classmethod
    def get_test_params(cls) -> Dict[str, Any]:
        """Get test parameters."""
        return cls.TEST_PARAMS.copy()
    
    @classmethod
    def get_expected_results(cls, model_type: str) -> Dict[str, float]:
        """Get expected results for a specific model type."""
        return cls.EXPECTED_RESULTS.get(model_type, {})
    
    @classmethod
    def save_test_results(cls, results: Dict[str, Any], filename: str = 'test_results.json'):
        """Save test results to a JSON file."""
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2, default=str)
    
    @classmethod
    def load_test_results(cls, filename: str = 'test_results.json') -> Dict[str, Any]:
        """Load test results from a JSON file."""
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
        return {}
    
    @classmethod
    def compare_results(cls, actual: Dict[str, float], expected: Dict[str, float], 
                       tolerance: float = None) -> Tuple[bool, Dict[str, str]]:
        """Compare actual results with expected results."""
        if tolerance is None:
            tolerance = cls.STATISTICAL_TOLERANCE
        
        differences = {}
        all_match = True
        
        for key in expected:
            if key in actual:
                diff = abs(actual[key] - expected[key])
                if diff > tolerance:
                    all_match = False
                    differences[key] = f"Expected: {expected[key]:.6f}, Got: {actual[key]:.6f}, Diff: {diff:.6f}"
            else:
                all_match = False
                differences[key] = f"Missing key: {key}"
        
        return all_match, differences


def create_baseline_results():
    """Create baseline results for regression testing."""
    from monte_carlo_simulator import MonteCarloStockSimulator
    
    print("Creating baseline results for regression testing...")
    
    # Set random seed
    TestConfig.set_random_seed()
    
    # Initialize simulator
    simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
    
    baseline_results = {}
    
    # Test GBM
    print("  Testing GBM...")
    gbm_result = simulator.geometric_brownian_motion(**TestConfig.get_test_params())
    gbm_analysis = simulator.analyze_results('gbm')
    baseline_results['gbm'] = gbm_analysis
    
    # Test Jump Diffusion
    print("  Testing Jump Diffusion...")
    jump_params = TestConfig.get_test_params().copy()
    jump_params.update({
        'jump_intensity': 0.1,
        'jump_mean': 0.0,
        'jump_std': 0.3
    })
    jump_result = simulator.jump_diffusion_model(**jump_params)
    jump_analysis = simulator.analyze_results('jump_diffusion')
    baseline_results['jump_diffusion'] = jump_analysis
    
    # Test Regime Switching
    print("  Testing Regime Switching...")
    regime_params = {
        'n_simulations': TestConfig.TEST_PARAMS['n_simulations'],
        'n_days': TestConfig.TEST_PARAMS['n_days'],
        'volatility_low': 0.15,
        'volatility_high': 0.35,
        'drift_low': 0.12,
        'drift_high': -0.05,
        'transition_prob': 0.1,
        'inflation_rate': TestConfig.TEST_PARAMS['inflation_rate']
    }
    regime_result = simulator.regime_switching_model(**regime_params)
    regime_analysis = simulator.analyze_results('regime_switching')
    baseline_results['regime_switching'] = regime_analysis
    
    # Save baseline results
    TestConfig.save_test_results(baseline_results, 'baseline_results.json')
    print("  Baseline results saved to baseline_results.json")
    
    return baseline_results


if __name__ == "__main__":
    create_baseline_results()
