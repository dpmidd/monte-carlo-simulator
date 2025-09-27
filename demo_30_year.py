#!/usr/bin/env python3
"""
30-Year Monte Carlo Simulation Demo

This script demonstrates 30-year Monte Carlo simulations for retirement planning.
"""

from long_term_simulator import LongTermMonteCarloSimulator

def demo_30_year_simulation(ticker: str = "VTWAX"):
    """
    Run a 30-year Monte Carlo simulation demo.
    
    Args:
        ticker: Stock ticker symbol
    """
    print(f"30-Year Monte Carlo Simulation Demo for {ticker}")
    print("=" * 50)
    
    # Initialize simulator
    simulator = LongTermMonteCarloSimulator(ticker=ticker)
    
    # Show historical data
    if simulator.historical_stats:
        print("HISTORICAL DATA")
        print("-" * 20)
        print(f"Data Period: {simulator.historical_stats['data_period']}")
        print(f"Years of Data: {simulator.historical_stats['years_of_data']:.1f}")
        print(f"Current Price: ${simulator.historical_stats['current_price']:.2f}")
        print(f"Annual Volatility: {simulator.historical_stats['annual_volatility']:.1%}")
        print(f"Annual Return: {simulator.historical_stats['annual_return']:.1%}")
        print(f"Sharpe Ratio: {simulator.historical_stats['sharpe_ratio']:.2f}")
        print()
    
    # Run 30-year simulation
    print("Running 30-year simulation...")
    results = simulator.simulate_long_term(
        years=30,
        n_simulations=1000,
        scenario="historical"
    )
    
    # Analyze results
    analysis = simulator.analyze_long_term_results('long_term')
    
    # Show results
    print("30-YEAR SIMULATION RESULTS")
    print("-" * 30)
    print(f"Initial Investment: ${analysis['initial_price']:,.2f}")
    print(f"Time Horizon: {analysis['years_simulated']:.0f} years")
    print()
    print("FINAL PORTFOLIO VALUE:")
    print(f"  Mean Value: ${analysis['mean_final_price']:,.2f}")
    print(f"  Median Value: ${analysis['median_final_price']:,.2f}")
    print(f"  10th Percentile: ${analysis['percentile_10']:,.2f}")
    print(f"  90th Percentile: ${analysis['percentile_90']:,.2f}")
    print()
    print("ANNUALIZED RETURNS:")
    print(f"  Mean Annual Return: {analysis['annualized_return_mean']:.1%}")
    print(f"  Volatility: {analysis['annualized_return_std']:.1%}")
    print(f"  Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
    print()
    print("PROBABILITY ANALYSIS:")
    print(f"  Chance of Loss: {analysis['probability_of_loss']:.1%}")
    print(f"  Chance of 2x Return: {analysis['probability_of_2x']:.1%}")
    print(f"  Chance of 5x Return: {analysis['probability_of_5x']:.1%}")
    print(f"  Chance of 10x Return: {analysis['probability_of_10x']:.1%}")
    print()
    print("SAFE WITHDRAWAL RATES:")
    print(f"  3% Rule: ${analysis['retirement_3_percent_rule']:,.0f}/year")
    print(f"  4% Rule: ${analysis['retirement_4_percent_rule']:,.0f}/year")
    print(f"  5% Rule: ${analysis['retirement_5_percent_rule']:,.0f}/year")
    print()
    
    # Ask about plotting
    try:
        plot_choice = input("Would you like to see visualizations? (y/n): ").lower().strip()
        if plot_choice in ['y', 'yes']:
            simulator.plot_long_term_results('long_term')
    except KeyboardInterrupt:
        print("\nSkipping visualizations...")
    
    print(f"\n30-year simulation completed for {ticker}!")
    return simulator, analysis

def main():
    """Main function for 30-year demo."""
    print("30-Year Monte Carlo Simulation Demo")
    print("=" * 40)
    
    # Get ticker from user
    ticker = input("Enter ticker symbol (e.g., VTWAX, AAPL, SPY, default: VTWAX): ").strip().upper()
    if not ticker:
        ticker = "VTWAX"
        print(f"Using default ticker: {ticker}")
    
    try:
        simulator, analysis = demo_30_year_simulation(ticker)
    except Exception as e:
        print(f"Error running simulation: {e}")

if __name__ == "__main__":
    main()
