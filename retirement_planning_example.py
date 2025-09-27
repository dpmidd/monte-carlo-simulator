#!/usr/bin/env python3
"""
Retirement Planning Example with Long-term Monte Carlo Simulations

This script demonstrates how to use the long-term simulator for retirement planning
with different scenarios and time horizons.
"""

from long_term_simulator import LongTermMonteCarloSimulator
import pandas as pd

def run_retirement_scenarios(ticker: str = "VTWAX"):
    """
    Run multiple retirement planning scenarios for a given ticker.
    
    Args:
        ticker: Stock ticker symbol
    """
    print(f"Retirement Planning Analysis for {ticker}")
    print("=" * 60)
    
    # Initialize simulator
    simulator = LongTermMonteCarloSimulator(ticker=ticker)
    
    # Show historical data summary
    if simulator.historical_stats:
        print("HISTORICAL DATA SUMMARY")
        print("-" * 30)
        print(f"Data Period: {simulator.historical_stats['data_period']}")
        print(f"Years of Data: {simulator.historical_stats['years_of_data']:.1f}")
        print(f"Annual Volatility: {simulator.historical_stats['annual_volatility']:.1%}")
        print(f"Annual Return: {simulator.historical_stats['annual_return']:.1%}")
        print(f"Sharpe Ratio: {simulator.historical_stats['sharpe_ratio']:.2f}")
        print(f"Max Drawdown: {simulator.historical_stats['max_drawdown']:.1%}")
        print()
    
    # Define scenarios to run
    scenarios = [
        {"name": "Conservative", "years": 30, "scenario": "conservative"},
        {"name": "Historical", "years": 30, "scenario": "historical"},
        {"name": "Optimistic", "years": 30, "scenario": "optimistic"},
        {"name": "Pessimistic", "years": 30, "scenario": "pessimistic"},
        {"name": "40-Year Conservative", "years": 40, "scenario": "conservative"},
        {"name": "40-Year Historical", "years": 40, "scenario": "historical"},
    ]
    
    results_summary = []
    
    for scenario_config in scenarios:
        print(f"Running {scenario_config['name']} scenario...")
        print("-" * 40)
        
        # Run simulation
        results = simulator.simulate_long_term(
            years=scenario_config['years'],
            n_simulations=1000,
            scenario=scenario_config['scenario']
        )
        
        # Analyze results
        analysis = simulator.analyze_long_term_results('long_term')
        
        # Store summary for comparison
        results_summary.append({
            'Scenario': scenario_config['name'],
            'Years': scenario_config['years'],
            'Mean Final Value': analysis['mean_final_price'],
            'Median Final Value': analysis['median_final_price'],
            '10th Percentile': analysis['percentile_10'],
            '90th Percentile': analysis['percentile_90'],
            'Annualized Return': analysis['annualized_return_mean'],
            'Volatility': analysis['annualized_return_std'],
            'Sharpe Ratio': analysis['sharpe_ratio'],
            'Prob of Loss': analysis['probability_of_loss'],
            'Prob of 2x': analysis['probability_of_2x'],
            'Prob of 5x': analysis['probability_of_5x'],
            '4% Rule': analysis['retirement_4_percent_rule'],
            '3% Rule': analysis['retirement_3_percent_rule'],
        })
        
        # Show key metrics
        print(f"Final Portfolio Value:")
        print(f"  Mean: ${analysis['mean_final_price']:,.0f}")
        print(f"  Median: ${analysis['median_final_price']:,.0f}")
        print(f"  10th Percentile: ${analysis['percentile_10']:,.0f}")
        print(f"  90th Percentile: ${analysis['percentile_90']:,.0f}")
        print()
        print(f"Returns:")
        print(f"  Annualized Return: {analysis['annualized_return_mean']:.1%}")
        print(f"  Volatility: {analysis['annualized_return_std']:.1%}")
        print(f"  Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
        print()
        print(f"Probabilities:")
        print(f"  Chance of Loss: {analysis['probability_of_loss']:.1%}")
        print(f"  Chance of 2x Return: {analysis['probability_of_2x']:.1%}")
        print(f"  Chance of 5x Return: {analysis['probability_of_5x']:.1%}")
        print()
        print(f"Safe Withdrawal Rates:")
        print(f"  4% Rule: ${analysis['retirement_4_percent_rule']:,.0f}/year")
        print(f"  3% Rule: ${analysis['retirement_3_percent_rule']:,.0f}/year")
        print()
        print("=" * 60)
    
    # Create comparison table
    print("SCENARIO COMPARISON")
    print("=" * 60)
    df = pd.DataFrame(results_summary)
    
    # Format the dataframe for better display
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', None)
    
    # Round numeric columns
    numeric_columns = ['Mean Final Value', 'Median Final Value', '10th Percentile', '90th Percentile', 
                      'Annualized Return', 'Volatility', 'Sharpe Ratio', 'Prob of Loss', 'Prob of 2x', 
                      'Prob of 5x', '4% Rule', '3% Rule']
    
    for col in numeric_columns:
        if col in df.columns:
            if 'Prob' in col or 'Return' in col or 'Volatility' in col:
                df[col] = df[col].apply(lambda x: f"{x:.1%}")
            elif 'Sharpe' in col:
                df[col] = df[col].apply(lambda x: f"{x:.2f}")
            else:
                df[col] = df[col].apply(lambda x: f"${x:,.0f}")
    
    print(df.to_string(index=False))
    
    return simulator, results_summary

def run_retirement_planning_analysis(ticker: str = "VTWAX"):
    """
    Run a comprehensive retirement planning analysis.
    
    Args:
        ticker: Stock ticker symbol
    """
    print(f"COMPREHENSIVE RETIREMENT PLANNING ANALYSIS")
    print(f"Ticker: {ticker}")
    print("=" * 60)
    
    # Initialize simulator
    simulator = LongTermMonteCarloSimulator(ticker=ticker)
    
    # Run scenarios
    simulator, results_summary = run_retirement_scenarios(ticker)
    
    # Additional analysis
    print("\nADDITIONAL INSIGHTS")
    print("=" * 30)
    
    # Find best and worst scenarios
    df = pd.DataFrame(results_summary)
    best_scenario = df.loc[df['Mean Final Value'].str.replace('$', '').str.replace(',', '').astype(float).idxmax()]
    worst_scenario = df.loc[df['Mean Final Value'].str.replace('$', '').str.replace(',', '').astype(float).idxmin()]
    
    print(f"Best Performing Scenario: {best_scenario['Scenario']}")
    print(f"  Mean Final Value: {best_scenario['Mean Final Value']}")
    print(f"  Annualized Return: {best_scenario['Annualized Return']}")
    print()
    print(f"Most Conservative Scenario: {worst_scenario['Scenario']}")
    print(f"  Mean Final Value: {worst_scenario['Mean Final Value']}")
    print(f"  Annualized Return: {worst_scenario['Annualized Return']}")
    print()
    
    # Retirement planning recommendations
    print("RETIREMENT PLANNING RECOMMENDATIONS")
    print("=" * 40)
    print("1. Use the 4% rule as a starting point for withdrawal planning")
    print("2. Consider the 3% rule for more conservative planning")
    print("3. Monitor your portfolio regularly and adjust as needed")
    print("4. Consider diversifying across different asset classes")
    print("5. Plan for different market scenarios (conservative, historical, optimistic)")
    print("6. Factor in inflation and taxes in your planning")
    print()
    
    # Ask about plotting
    try:
        plot_choice = input("Would you like to see visualizations for the historical scenario? (y/n): ").lower().strip()
        if plot_choice in ['y', 'yes']:
            # Run historical scenario for plotting
            simulator.simulate_long_term(years=30, n_simulations=1000, scenario="historical")
            simulator.plot_long_term_results('long_term')
    except KeyboardInterrupt:
        print("\nSkipping visualizations...")
    
    print(f"\nRetirement planning analysis completed for {ticker}!")

def main():
    """Main function for retirement planning example."""
    print("Retirement Planning with Monte Carlo Simulations")
    print("=" * 50)
    
    # Get ticker from user
    ticker = input("Enter ticker symbol (e.g., VTWAX, AAPL, SPY, default: VTWAX): ").strip().upper()
    if not ticker:
        ticker = "VTWAX"
        print(f"Using default ticker: {ticker}")
    
    try:
        run_retirement_planning_analysis(ticker)
    except Exception as e:
        print(f"Error running analysis: {e}")

if __name__ == "__main__":
    main()
