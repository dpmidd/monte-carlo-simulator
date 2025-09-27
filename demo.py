#!/usr/bin/env python3
"""
Demo script for Monte Carlo Stock Price Simulator

This script demonstrates the key features of the simulator with pre-defined scenarios.
"""

from monte_carlo_simulator import MonteCarloStockSimulator
import pandas as pd

def run_demo():
    """Run a comprehensive demo of the simulator."""
    
    print("Monte Carlo Stock Price Simulator - Demo")
    print("=" * 45)
    print("This demo shows different simulation scenarios and their results.")
    print()
    
    # Initialize simulator
    simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
    
    # Scenario 1: Conservative Blue-Chip Stock
    print("1. Conservative Blue-Chip Stock")
    print("-" * 35)
    print("Parameters: Low volatility, moderate growth, dividends")
    
    conservative = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=252,
        volatility=0.15,
        drift=0.08,
        dividend_yield=0.03,
        inflation_rate=0.02
    )
    conservative_analysis = simulator.analyze_results('gbm')
    
    print(f"  Initial Price: ${simulator.initial_price:.2f}")
    print(f"  Mean Final Price: ${conservative_analysis['mean_final_price']:.2f}")
    print(f"  Expected Return: {conservative_analysis['total_return_mean']:.1%}")
    print(f"  Sharpe Ratio: {conservative_analysis['sharpe_ratio']:.2f}")
    print(f"  Value at Risk (95%): ${conservative_analysis['var_95']:.2f}")
    print()
    
    # Scenario 2: Growth Stock
    print("2. Growth Stock")
    print("-" * 15)
    print("Parameters: High volatility, high growth, no dividends")
    
    growth = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=252,
        volatility=0.35,
        drift=0.15,
        dividend_yield=0.0,
        inflation_rate=0.02
    )
    growth_analysis = simulator.analyze_results('gbm')
    
    print(f"  Initial Price: ${simulator.initial_price:.2f}")
    print(f"  Mean Final Price: ${growth_analysis['mean_final_price']:.2f}")
    print(f"  Expected Return: {growth_analysis['total_return_mean']:.1%}")
    print(f"  Sharpe Ratio: {growth_analysis['sharpe_ratio']:.2f}")
    print(f"  Value at Risk (95%): ${growth_analysis['var_95']:.2f}")
    print()
    
    # Scenario 3: Jump Diffusion (Market Crashes)
    print("3. Jump Diffusion Model (Market Crashes)")
    print("-" * 45)
    print("Parameters: Includes sudden price jumps and crashes")
    
    jump_diff = simulator.jump_diffusion_model(
        n_simulations=1000,
        n_days=252,
        volatility=0.20,
        jump_intensity=0.05,
        jump_mean=-0.1,
        jump_std=0.2,
        inflation_rate=0.02
    )
    jump_analysis = simulator.analyze_results('jump_diffusion')
    
    print(f"  Initial Price: ${simulator.initial_price:.2f}")
    print(f"  Mean Final Price: ${jump_analysis['mean_final_price']:.2f}")
    print(f"  Expected Return: {jump_analysis['total_return_mean']:.1%}")
    print(f"  Sharpe Ratio: {jump_analysis['sharpe_ratio']:.2f}")
    print(f"  Value at Risk (95%): ${jump_analysis['var_95']:.2f}")
    print()
    
    # Scenario 4: Regime Switching (Bull/Bear Markets)
    print("4. Regime Switching Model (Bull/Bear Markets)")
    print("-" * 45)
    print("Parameters: Alternates between bull and bear market regimes")
    
    regime_switch = simulator.regime_switching_model(
        n_simulations=1000,
        n_days=252,
        volatility_low=0.15,
        volatility_high=0.35,
        drift_low=0.12,
        drift_high=-0.05,
        transition_prob=0.05,
        inflation_rate=0.02
    )
    regime_analysis = simulator.analyze_results('regime_switching')
    
    print(f"  Initial Price: ${simulator.initial_price:.2f}")
    print(f"  Mean Final Price: ${regime_analysis['mean_final_price']:.2f}")
    print(f"  Expected Return: {regime_analysis['total_return_mean']:.1%}")
    print(f"  Sharpe Ratio: {regime_analysis['sharpe_ratio']:.2f}")
    print(f"  Value at Risk (95%): ${regime_analysis['var_95']:.2f}")
    print()
    
    # Compare all scenarios
    print("5. Scenario Comparison")
    print("-" * 25)
    scenarios = ['gbm', 'jump_diffusion', 'regime_switching']
    comparison_df = simulator.compare_scenarios(scenarios)
    
    # Create a simplified comparison table
    comparison_data = []
    for _, row in comparison_df.iterrows():
        comparison_data.append({
            'Scenario': row['Scenario'],
            'Mean Price': f"${row['Mean Final Price']:.2f}",
            'Expected Return': f"{row['Mean Return']:.1%}",
            'Sharpe Ratio': f"{row['Sharpe Ratio']:.2f}",
            'VaR (95%)': f"${row['VaR (95%)']:.2f}"
        })
    
    comparison_table = pd.DataFrame(comparison_data)
    print(comparison_table.to_string(index=False))
    print()
    
    # Show some key insights
    print("6. Key Insights")
    print("-" * 15)
    print("• Conservative stocks have lower volatility but also lower returns")
    print("• Growth stocks offer higher returns but with much higher risk")
    print("• Jump diffusion models show the impact of market crashes")
    print("• Regime switching captures the cyclical nature of markets")
    print("• All models account for inflation in their calculations")
    print()
    
    # Ask about visualization
    try:
        show_plots = input("Would you like to see visualizations? (y/n): ").lower().strip()
        if show_plots in ['y', 'yes']:
            print("\nGenerating visualizations...")
            simulator.plot_simulation_paths('gbm', n_paths=30)
            simulator.plot_distribution('gbm')
            print("Visualizations completed!")
    except KeyboardInterrupt:
        print("\nSkipping visualizations...")
    
    print("\n" + "=" * 45)
    print("Demo completed successfully!")
    print("=" * 45)
    print("\nTo run your own simulations:")
    print("  python interactive_simulator.py     # Interactive mode")
    print("  python example_usage.py             # More examples")
    print("  python monte_carlo_simulator.py     # Full examples")

if __name__ == "__main__":
    try:
        run_demo()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please check that all required packages are installed.")
