#!/usr/bin/env python3
"""
Command-line script for running long-term Monte Carlo simulations.

Usage:
    python3 run_long_term.py VTWAX --years 30
    python3 run_long_term.py VTWAX --years 40 --scenario conservative
    python3 run_long_term.py SPY --years 25 --scenario optimistic
"""

import sys
import argparse
from long_term_simulator import run_long_term_simulation

def main():
    parser = argparse.ArgumentParser(description='Run long-term Monte Carlo simulation for a stock ticker')
    parser.add_argument('ticker', help='Stock ticker symbol (e.g., VTWAX, AAPL, SPY)')
    parser.add_argument('--years', type=int, default=30, help='Number of years to simulate (1-50)')
    parser.add_argument('--scenario', choices=['historical', 'conservative', 'optimistic', 'pessimistic'], 
                       default='historical', help='Simulation scenario')
    parser.add_argument('--simulations', type=int, default=1000, help='Number of simulation paths')
    
    args = parser.parse_args()
    
    # Validate years
    if args.years < 1 or args.years > 50:
        print("Error: Years must be between 1 and 50")
        sys.exit(1)
    
    print(f"Running {args.years}-year {args.scenario} simulation for {args.ticker}")
    print(f"Parameters: {args.simulations} simulations")
    print("-" * 50)
    
    try:
        # Import and run the simulation
        from long_term_simulator import LongTermMonteCarloSimulator
        
        simulator = LongTermMonteCarloSimulator(ticker=args.ticker)
        
        # Show historical summary if available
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
        results = simulator.simulate_long_term(
            years=args.years,
            n_simulations=args.simulations,
            scenario=args.scenario
        )
        
        # Analyze results
        analysis = simulator.analyze_long_term_results('long_term')
        
        # Show retirement summary
        print(simulator.get_retirement_summary('long_term'))
        
        # Ask about plotting
        try:
            plot_choice = input("\nWould you like to see visualizations? (y/n): ").lower().strip()
            if plot_choice in ['y', 'yes']:
                simulator.plot_long_term_results('long_term')
        except KeyboardInterrupt:
            print("\nSkipping visualizations...")
        
        print(f"\nLong-term simulation completed successfully for {args.ticker}!")
        
    except Exception as e:
        print(f"Error running simulation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
