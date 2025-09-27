#!/usr/bin/env python3
"""
Pytest-based test suite for Monte Carlo Stock Price Simulator

This module provides comprehensive tests using pytest framework.
"""

import pytest
import numpy as np
import pandas as pd
from monte_carlo_simulator import MonteCarloStockSimulator
from test_config import TestConfig
import os
import tempfile

@pytest.fixture
def simulator():
    """Create a simulator instance for testing."""
    return MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)

@pytest.fixture
def test_params():
    """Get test parameters."""
    return TestConfig.get_test_params()

@pytest.fixture
def random_seed():
    """Set random seed for reproducible tests."""
    np.random.seed(TestConfig.RANDOM_SEED)
    return TestConfig.RANDOM_SEED

class TestMonteCarloSimulator:
    """Test cases for MonteCarloStockSimulator class."""
    
    def test_initialization(self, simulator):
        """Test simulator initialization."""
        assert simulator.initial_price == 100.0
        assert simulator.risk_free_rate == 0.03
        assert isinstance(simulator.simulations, dict)
        assert isinstance(simulator.results, dict)
    
    def test_geometric_brownian_motion_basic(self, simulator, test_params, random_seed):
        """Test basic GBM functionality."""
        result = simulator.geometric_brownian_motion(**test_params)
        
        # Check shape
        assert result.shape == (test_params['n_days'] + 1, test_params['n_simulations'])
        
        # Check initial price
        assert result.iloc[0, 0] == simulator.initial_price
        
        # Check all prices are positive
        assert (result > 0).all().all()
        
        # Check that simulation is stored
        assert 'gbm' in simulator.simulations
    
    def test_geometric_brownian_motion_consistency(self, simulator, test_params, random_seed):
        """Test GBM consistency with same seed."""
        # Run simulation twice with same seed
        np.random.seed(random_seed)
        result1 = simulator.geometric_brownian_motion(**test_params)
        
        # Create new simulator to avoid interference
        simulator2 = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        np.random.seed(random_seed)
        result2 = simulator2.geometric_brownian_motion(**test_params)
        
        # Results should be identical
        pd.testing.assert_frame_equal(result1, result2)
    
    def test_jump_diffusion_basic(self, simulator, random_seed):
        """Test basic jump diffusion functionality."""
        jump_params = {
            'n_simulations': 100,
            'n_days': 10,
            'volatility': 0.2,
            'jump_intensity': 0.1,
            'jump_mean': 0.0,
            'jump_std': 0.3,
            'inflation_rate': 0.03
        }
        
        result = simulator.jump_diffusion_model(**jump_params)
        
        # Check shape
        assert result.shape == (jump_params['n_days'] + 1, jump_params['n_simulations'])
        
        # Check initial price
        assert result.iloc[0, 0] == simulator.initial_price
        
        # Check all prices are positive
        assert (result > 0).all().all()
        
        # Check that simulation is stored
        assert 'jump_diffusion' in simulator.simulations
    
    def test_regime_switching_basic(self, simulator, random_seed):
        """Test basic regime switching functionality."""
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
        
        result = simulator.regime_switching_model(**regime_params)
        
        # Check shape
        assert result.shape == (regime_params['n_days'] + 1, regime_params['n_simulations'])
        
        # Check initial price
        assert result.iloc[0, 0] == simulator.initial_price
        
        # Check all prices are positive
        assert (result > 0).all().all()
        
        # Check that simulation is stored
        assert 'regime_switching' in simulator.simulations
    
    def test_analysis_results(self, simulator, test_params, random_seed):
        """Test analysis results functionality."""
        # Run simulation
        simulator.geometric_brownian_motion(**test_params)
        
        # Analyze results
        analysis = simulator.analyze_results('gbm')
        
        # Check that all required keys are present
        required_keys = [
            'mean_final_price', 'median_final_price', 'std_final_price',
            'min_final_price', 'max_final_price', 'percentile_5', 'percentile_25',
            'percentile_75', 'percentile_95', 'total_return_mean', 'total_return_std',
            'sharpe_ratio', 'var_95', 'cvar_95'
        ]
        
        for key in required_keys:
            assert key in analysis
            assert isinstance(analysis[key], (int, float))
        
        # Check logical relationships
        assert analysis['min_final_price'] <= analysis['mean_final_price']
        assert analysis['mean_final_price'] <= analysis['max_final_price']
        assert analysis['percentile_5'] <= analysis['percentile_25']
        assert analysis['percentile_25'] <= analysis['percentile_75']
        assert analysis['percentile_75'] <= analysis['percentile_95']
    
    def test_analysis_consistency(self, simulator, test_params, random_seed):
        """Test analysis consistency."""
        # Run simulation
        simulator.geometric_brownian_motion(**test_params)
        
        # Analyze results twice
        analysis1 = simulator.analyze_results('gbm')
        analysis2 = simulator.analyze_results('gbm')
        
        # Results should be identical
        assert analysis1 == analysis2
    
    def test_export_results(self, simulator, test_params, random_seed):
        """Test results export functionality."""
        # Run simulation
        simulator.geometric_brownian_motion(**test_params)
        
        # Export to temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            filename = f.name
        
        try:
            simulator.export_results('gbm', filename)
            
            # Check file exists
            assert os.path.exists(filename)
            
            # Read back and verify
            exported_data = pd.read_csv(filename, index_col=0)
            original_data = simulator.simulations['gbm']['data']
            
            pd.testing.assert_frame_equal(exported_data, original_data)
        
        finally:
            # Clean up
            if os.path.exists(filename):
                os.unlink(filename)
    
    def test_invalid_parameters(self, simulator):
        """Test handling of invalid parameters."""
        # Test negative volatility
        with pytest.raises(ValueError):
            simulator.geometric_brownian_motion(
                n_simulations=10,
                n_days=10,
                volatility=-0.1
            )
        
        # Test zero simulations
        with pytest.raises(ValueError):
            simulator.geometric_brownian_motion(
                n_simulations=0,
                n_days=10
            )
        
        # Test negative days
        with pytest.raises(ValueError):
            simulator.geometric_brownian_motion(
                n_simulations=10,
                n_days=-1
            )
    
    def test_multiple_simulations(self, simulator, random_seed):
        """Test multiple simulations don't interfere."""
        # Run first simulation
        simulator.geometric_brownian_motion(n_simulations=10, n_days=5, volatility=0.2)
        
        # Run second simulation
        simulator.jump_diffusion_model(
            n_simulations=10, n_days=5, volatility=0.2,
            jump_intensity=0.1, jump_mean=0.0, jump_std=0.3
        )
        
        # Both simulations should be stored
        assert 'gbm' in simulator.simulations
        assert 'jump_diffusion' in simulator.simulations
        
        # Results should be different
        gbm_data = simulator.simulations['gbm']['data']
        jump_data = simulator.simulations['jump_diffusion']['data']
        
        assert not gbm_data.equals(jump_data)
    
    def test_inflation_adjustment(self, simulator, random_seed):
        """Test inflation adjustment in calculations."""
        # Test with and without inflation
        np.random.seed(random_seed)
        simulator.geometric_brownian_motion(
            n_simulations=1000, n_days=252, volatility=0.2, drift=0.08, inflation_rate=0.0
        )
        analysis_no_inflation = simulator.analyze_results('gbm')
        
        # Clear previous simulation
        simulator.simulations.clear()
        simulator.results.clear()
        
        np.random.seed(random_seed)
        simulator.geometric_brownian_motion(
            n_simulations=1000, n_days=252, volatility=0.2, drift=0.08, inflation_rate=0.03
        )
        analysis_with_inflation = simulator.analyze_results('gbm')
        
        # With inflation, expected return should be lower
        assert analysis_with_inflation['total_return_mean'] < analysis_no_inflation['total_return_mean']


class TestStatisticalProperties:
    """Test statistical properties of simulations."""
    
    def test_expected_values_gbm(self, simulator, random_seed):
        """Test that GBM results match expected theoretical values."""
        # Use parameters that should give predictable results
        test_params = {
            'n_simulations': 10000,  # Large number for better statistics
            'n_days': 252,  # One year
            'volatility': 0.2,
            'drift': 0.08,
            'dividend_yield': 0.0,
            'inflation_rate': 0.0
        }
        
        np.random.seed(random_seed)
        simulator.geometric_brownian_motion(**test_params)
        analysis = simulator.analyze_results('gbm')
        
        # Expected return should be close to drift
        expected_return = test_params['drift']
        actual_return = analysis['total_return_mean']
        
        # Allow for statistical variation
        assert abs(actual_return - expected_return) < 0.05
        
        # Expected volatility should be close to input volatility
        expected_vol = test_params['volatility']
        actual_vol = analysis['total_return_std']
        
        # Allow for statistical variation
        assert abs(actual_vol - expected_vol) < 0.05
    
    def test_positive_prices(self, simulator, random_seed):
        """Test that all simulated prices are positive."""
        test_params = {
            'n_simulations': 100,
            'n_days': 100,
            'volatility': 0.5,  # High volatility
            'drift': 0.01,  # Low drift
            'inflation_rate': 0.0
        }
        
        np.random.seed(random_seed)
        result = simulator.geometric_brownian_motion(**test_params)
        
        # All prices should be positive
        assert (result > 0).all().all()
    
    def test_price_monotonicity(self, simulator, random_seed):
        """Test that price changes are reasonable."""
        test_params = {
            'n_simulations': 100,
            'n_days': 10,
            'volatility': 0.1,  # Low volatility
            'drift': 0.05,  # Moderate drift
            'inflation_rate': 0.0
        }
        
        np.random.seed(random_seed)
        result = simulator.geometric_brownian_motion(**test_params)
        
        # Check that price changes are not too extreme
        price_changes = result.pct_change().dropna()
        max_change = price_changes.abs().max().max()
        
        # Maximum daily change should be reasonable (less than 50%)
        assert max_change < 0.5


@pytest.mark.performance
class TestPerformance:
    """Performance tests."""
    
    def test_simulation_speed(self, simulator, random_seed):
        """Test that simulations complete in reasonable time."""
        import time
        
        test_params = {
            'n_simulations': 1000,
            'n_days': 252,
            'volatility': 0.2,
            'drift': 0.08,
            'inflation_rate': 0.0
        }
        
        start_time = time.time()
        simulator.geometric_brownian_motion(**test_params)
        end_time = time.time()
        
        duration = end_time - start_time
        
        # Should complete in less than 5 seconds
        assert duration < 5.0
    
    def test_memory_usage(self, simulator, random_seed):
        """Test that simulations don't use excessive memory."""
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        initial_memory = process.memory_info().rss
        
        # Run large simulation
        test_params = {
            'n_simulations': 5000,
            'n_days': 252,
            'volatility': 0.2,
            'drift': 0.08,
            'inflation_rate': 0.0
        }
        
        simulator.geometric_brownian_motion(**test_params)
        
        final_memory = process.memory_info().rss
        memory_increase = final_memory - initial_memory
        
        # Memory increase should be reasonable (less than 500MB)
        assert memory_increase < 500 * 1024 * 1024


@pytest.mark.regression
class TestRegression:
    """Regression tests to ensure consistency."""
    
    def test_known_results_regression(self, simulator, random_seed):
        """Test against known results to detect regressions."""
        # Run simulation with known parameters
        test_params = {
            'n_simulations': 1000,
            'n_days': 252,
            'volatility': 0.2,
            'drift': 0.08,
            'inflation_rate': 0.0
        }
        
        np.random.seed(random_seed)
        simulator.geometric_brownian_motion(**test_params)
        analysis = simulator.analyze_results('gbm')
        
        # Check that results are within expected ranges
        assert 100 < analysis['mean_final_price'] < 150
        assert 15 < analysis['std_final_price'] < 25
        assert 0.05 < analysis['total_return_mean'] < 0.15
        assert 0.15 < analysis['total_return_std'] < 0.25
    
    def test_seed_reproducibility(self, simulator, random_seed):
        """Test that same seed produces same results."""
        test_params = {
            'n_simulations': 100,
            'n_days': 10,
            'volatility': 0.2,
            'drift': 0.08,
            'inflation_rate': 0.0
        }
        
        # Run simulation twice with same seed
        np.random.seed(random_seed)
        result1 = simulator.geometric_brownian_motion(**test_params)
        
        simulator2 = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
        np.random.seed(random_seed)
        result2 = simulator2.geometric_brownian_motion(**test_params)
        
        # Results should be identical
        pd.testing.assert_frame_equal(result1, result2)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
