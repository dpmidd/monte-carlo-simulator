#!/usr/bin/env python3
"""
Example usage of the Monte Carlo Stock Price Simulator

This script demonstrates how to use the MonteCarloStockSimulator class
to run various simulations and analyze results.
"""

from monte_carlo_simulator import MonteCarloStockSimulator
import pandas as pd

def run_basic_example():
    """Run a basic example with different scenarios."""
    
    print("Monte Carlo Stock Price Simulation - Basic Example")
    print("=" * 55)
    
    # Initialize the simulator
    simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
    
    # Scenario 1: Conservative stock (low volatility, moderate growth)
    print("\n1. Conservative Stock Simulation")
    print("-" * 35)
    conservative = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=252,  # 1 year of trading days
        volatility=0.15,  # 15% annual volatility
        drift=0.08,  # 8% expected annual return
        dividend_yield=0.02,  # 2% dividend yield
        inflation_rate=0.03  # 3% inflation
    )
    conservative_analysis = simulator.analyze_results('gbm')
    
    print(f"Mean final price: ${conservative_analysis['mean_final_price']:.2f}")
    print(f"Expected return: {conservative_analysis['total_return_mean']:.1%}")
    print(f"Sharpe ratio: {conservative_analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${conservative_analysis['var_95']:.2f}")
    
    # Scenario 2: Growth stock (high volatility, high growth)
    print("\n2. Growth Stock Simulation")
    print("-" * 30)
    growth = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=252,
        volatility=0.35,  # 35% annual volatility
        drift=0.15,  # 15% expected annual return
        dividend_yield=0.0,  # No dividends
        inflation_rate=0.03
    )
    growth_analysis = simulator.analyze_results('gbm')
    
    print(f"Mean final price: ${growth_analysis['mean_final_price']:.2f}")
    print(f"Expected return: {growth_analysis['total_return_mean']:.1%}")
    print(f"Sharpe ratio: {growth_analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${growth_analysis['var_95']:.2f}")
    
    # Scenario 3: Jump diffusion (market crashes)
    print("\n3. Jump Diffusion Simulation (Market Crashes)")
    print("-" * 45)
    jump_diff = simulator.jump_diffusion_model(
        n_simulations=1000,
        n_days=252,
        volatility=0.20,
        jump_intensity=0.05,  # 5% chance of jump per year
        jump_mean=-0.1,  # Average jump is -10%
        jump_std=0.15,  # Jump volatility
        inflation_rate=0.03
    )
    jump_analysis = simulator.analyze_results('jump_diffusion')
    
    print(f"Mean final price: ${jump_analysis['mean_final_price']:.2f}")
    print(f"Expected return: {jump_analysis['total_return_mean']:.1%}")
    print(f"Sharpe ratio: {jump_analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${jump_analysis['var_95']:.2f}")
    
    # Compare all scenarios
    print("\n4. Scenario Comparison")
    print("-" * 25)
    scenarios = ['gbm', 'jump_diffusion']
    comparison = simulator.compare_scenarios(scenarios)
    print(comparison.to_string(index=False, float_format='%.2f'))
    
    # Generate visualizations
    print("\nGenerating visualizations...")
    simulator.plot_simulation_paths('gbm', n_paths=30)
    simulator.plot_distribution('gbm')
    
    return simulator

def run_advanced_example():
    """Run an advanced example with regime switching."""
    
    print("\n\nMonte Carlo Stock Price Simulation - Advanced Example")
    print("=" * 60)
    
    simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
    
    # Regime switching model (bull/bear markets)
    print("\nRegime Switching Model (Bull/Bear Markets)")
    print("-" * 40)
    
    regime_sim = simulator.regime_switching_model(
        n_simulations=1000,
        n_days=252,
        volatility_low=0.15,  # Bull market volatility
        volatility_high=0.35,  # Bear market volatility
        drift_low=0.12,  # Bull market return
        drift_high=-0.05,  # Bear market return
        transition_prob=0.05,  # 5% chance of regime change per day
        inflation_rate=0.03
    )
    
    regime_analysis = simulator.analyze_results('regime_switching')
    
    print(f"Mean final price: ${regime_analysis['mean_final_price']:.2f}")
    print(f"Expected return: {regime_analysis['total_return_mean']:.1%}")
    print(f"Sharpe ratio: {regime_analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${regime_analysis['var_95']:.2f}")
    
    # Generate visualizations
    print("\nGenerating regime switching visualizations...")
    simulator.plot_simulation_paths('regime_switching', n_paths=30)
    simulator.plot_distribution('regime_switching')
    
    return simulator

def run_custom_scenario():
    """Run a custom scenario with specific parameters."""
    
    print("\n\nMonte Carlo Stock Price Simulation - Custom Scenario")
    print("=" * 55)
    
    # Create a new simulator instance
    simulator = MonteCarloStockSimulator(initial_price=50.0, risk_free_rate=0.04)
    
    # Custom scenario: Tech stock with high volatility and growth
    print("\nTech Stock Simulation (High Growth, High Risk)")
    print("-" * 45)
    
    tech_stock = simulator.geometric_brownian_motion(
        n_simulations=2000,  # More simulations for better statistics
        n_days=504,  # 2 years
        volatility=0.40,  # Very high volatility
        drift=0.20,  # High expected return
        dividend_yield=0.0,  # No dividends
        inflation_rate=0.04  # Higher inflation
    )
    
    tech_analysis = simulator.analyze_results('gbm')
    
    print(f"Initial price: ${simulator.initial_price:.2f}")
    print(f"Mean final price: ${tech_analysis['mean_final_price']:.2f}")
    print(f"Expected return: {tech_analysis['total_return_mean']:.1%}")
    print(f"Sharpe ratio: {tech_analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${tech_analysis['var_95']:.2f}")
    print(f"Maximum possible price: ${tech_analysis['max_final_price']:.2f}")
    print(f"Minimum possible price: ${tech_analysis['min_final_price']:.2f}")
    
    # Export results
    simulator.export_results('gbm', 'tech_stock_simulation.csv')
    
    return simulator

if __name__ == "__main__":
    # Run all examples
    basic_simulator = run_basic_example()
    advanced_simulator = run_advanced_example()
    custom_simulator = run_custom_scenario()
    
    print("\n" + "=" * 60)
    print("All simulations completed successfully!")
    print("Check the generated plots and CSV files for detailed results.")
    print("=" * 60)
