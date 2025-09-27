#!/usr/bin/env python3
"""
Quick Example: Monte Carlo Simulation Arguments

This script shows how to use different simulation arguments
with the Monte Carlo Stock Price Simulator.
"""

from monte_carlo_simulator import MonteCarloStockSimulator

def main():
    print("Monte Carlo Simulation - Quick Examples")
    print("=" * 45)
    
    # Initialize simulator
    simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
    
    print("\n1. Basic GBM Simulation (Minimal Arguments)")
    print("-" * 45)
    # Only required arguments - all others use defaults
    result1 = simulator.geometric_brownian_motion()
    print(f"   Shape: {result1.shape}")
    print(f"   Initial price: ${result1.iloc[0, 0]:.2f}")
    print(f"   Final price (mean): ${result1.iloc[-1].mean():.2f}")
    
    print("\n2. Custom GBM Simulation")
    print("-" * 30)
    # Custom parameters
    result2 = simulator.geometric_brownian_motion(
        n_simulations=500,      # 500 simulation paths
        n_days=100,             # 100 trading days
        volatility=0.25,        # 25% annual volatility
        drift=0.10,             # 10% expected return
        dividend_yield=0.02,    # 2% dividend yield
        inflation_rate=0.03     # 3% inflation
    )
    print(f"   Shape: {result2.shape}")
    print(f"   Volatility: 25%")
    print(f"   Expected return: 10%")
    print(f"   Dividend yield: 2%")
    print(f"   Inflation: 3%")
    
    print("\n3. Jump Diffusion Simulation")
    print("-" * 35)
    # Jump diffusion with market crashes
    result3 = simulator.jump_diffusion_model(
        n_simulations=1000,
        n_days=252,
        volatility=0.20,
        drift=0.08,
        jump_intensity=0.05,    # 5% chance of jump per year
        jump_mean=-0.1,         # Average jump is -10% (crash)
        jump_std=0.2,           # Jump volatility
        inflation_rate=0.02
    )
    print(f"   Shape: {result3.shape}")
    print(f"   Jump intensity: 5% per year")
    print(f"   Jump mean: -10% (crashes)")
    print(f"   Jump volatility: 20%")
    
    print("\n4. Regime Switching Simulation")
    print("-" * 35)
    # Bull/bear market cycles
    result4 = simulator.regime_switching_model(
        n_simulations=1000,
        n_days=252,
        volatility_low=0.15,    # Bull market volatility
        volatility_high=0.35,   # Bear market volatility
        drift_low=0.12,         # Bull market return
        drift_high=-0.05,       # Bear market return
        transition_prob=0.05,   # 5% chance of regime change per day
        inflation_rate=0.02
    )
    print(f"   Shape: {result4.shape}")
    print(f"   Low volatility: 15%")
    print(f"   High volatility: 35%")
    print(f"   Transition probability: 5% per day")
    
    print("\n5. High-Frequency Trading Simulation")
    print("-" * 40)
    # Short-term, high volatility
    result5 = simulator.geometric_brownian_motion(
        n_simulations=2000,     # More simulations for better stats
        n_days=5,               # 5 trading days
        volatility=0.4,         # High volatility
        drift=0.0,              # No drift
        dividend_yield=0.0,
        inflation_rate=0.0
    )
    print(f"   Shape: {result5.shape}")
    print(f"   High volatility: 40%")
    print(f"   No drift")
    print(f"   Short-term: 5 days")
    
    print("\n6. Long-Term Investment Simulation")
    print("-" * 40)
    # 5-year simulation
    result6 = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=1260,            # 5 years * 252 trading days
        volatility=0.18,
        drift=0.08,
        dividend_yield=0.025,   # 2.5% dividend yield
        inflation_rate=0.03
    )
    print(f"   Shape: {result6.shape}")
    print(f"   Long-term: 5 years")
    print(f"   Moderate volatility: 18%")
    print(f"   Expected return: 8%")
    print(f"   Dividend yield: 2.5%")
    
    print("\n" + "=" * 45)
    print("All simulations completed successfully!")
    print("=" * 45)
    
    print("\nTo analyze results, use:")
    print("  analysis = simulator.analyze_results('gbm')")
    print("  print(f'Expected return: {analysis[\"total_return_mean\"]:.1%}')")
    print("  print(f'Sharpe ratio: {analysis[\"sharpe_ratio\"]:.2f}')")
    
    print("\nTo visualize results, use:")
    print("  simulator.plot_simulation_paths('gbm')")
    print("  simulator.plot_distribution('gbm')")

if __name__ == "__main__":
    main()
