#!/usr/bin/env python3
"""
Test script for long-term Monte Carlo simulations (non-interactive)
"""

from long_term_simulator import LongTermMonteCarloSimulator

def test_long_term_simulation(ticker: str = "VTWAX", years: int = 30):
    """
    Test long-term simulation without interactive prompts.
    
    Args:
        ticker: Stock ticker symbol
        years: Number of years to simulate
    """
    print(f"Testing {years}-year simulation for {ticker}")
    print("=" * 50)
    
    # Initialize simulator
    simulator = LongTermMonteCarloSimulator(ticker=ticker)
    
    # Show historical data
    if simulator.historical_stats:
        print("HISTORICAL DATA SUMMARY")
        print("-" * 30)
        print(f"Data Period: {simulator.historical_stats['data_period']}")
        print(f"Years of Data: {simulator.historical_stats['years_of_data']:.1f}")
        print(f"Current Price: ${simulator.historical_stats['current_price']:.2f}")
        print(f"Annual Volatility: {simulator.historical_stats['annual_volatility']:.1%}")
        print(f"Annual Return: {simulator.historical_stats['annual_return']:.1%}")
        print(f"Sharpe Ratio: {simulator.historical_stats['sharpe_ratio']:.2f}")
        print()
    
    # Run simulation
    print(f"Running {years}-year simulation...")
    results = simulator.simulate_long_term(
        years=years,
        n_simulations=1000,
        scenario="historical"
    )
    
    # Analyze results
    analysis = simulator.analyze_long_term_results('long_term')
    
    # Show results
    print("SIMULATION RESULTS")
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
    
    print(f"✅ {years}-year simulation completed successfully for {ticker}!")
    return simulator, analysis

def main():
    """Test different time horizons."""
    tickers = ["VTWAX", "SPY", "AAPL"]
    years = [10, 20, 30, 40]
    
    for ticker in tickers:
        print(f"\n{'='*60}")
        print(f"TESTING {ticker}")
        print(f"{'='*60}")
        
        for year in years:
            try:
                print(f"\n--- {year}-Year Simulation ---")
                simulator, analysis = test_long_term_simulation(ticker, year)
                print(f"✅ {ticker} {year}-year simulation: SUCCESS")
            except Exception as e:
                print(f"❌ {ticker} {year}-year simulation: FAILED - {e}")
        
        print(f"\n{ticker} testing completed!")

if __name__ == "__main__":
    main()
