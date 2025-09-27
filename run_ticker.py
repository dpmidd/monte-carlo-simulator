#!/usr/bin/env python3
"""
Command-line script for running ticker-based Monte Carlo simulations.

Usage:
    python3 run_ticker.py VTWAX
    python3 run_ticker.py AAPL --scenario aggressive
    python3 run_ticker.py SPY --scenario stress --days 500
"""

import sys
import argparse
from ticker_simulator import run_ticker_simulation

def main():
    parser = argparse.ArgumentParser(description='Run Monte Carlo simulation for a stock ticker')
    parser.add_argument('ticker', help='Stock ticker symbol (e.g., VTWAX, AAPL, SPY)')
    parser.add_argument('--scenario', choices=['historical', 'conservative', 'aggressive', 'stress'], 
                       default='historical', help='Simulation scenario')
    parser.add_argument('--simulations', type=int, default=1000, help='Number of simulation paths')
    parser.add_argument('--days', type=int, default=252, help='Number of trading days to simulate')
    
    args = parser.parse_args()
    
    print(f"Running {args.scenario} simulation for {args.ticker}")
    print(f"Parameters: {args.simulations} simulations, {args.days} days")
    print("-" * 50)
    
    try:
        # Import and run the simulation
        from ticker_simulator import TickerMonteCarloSimulator
        
        simulator = TickerMonteCarloSimulator(ticker=args.ticker)
        print(simulator.get_historical_summary())
        
        # Run simulation based on scenario
        if args.scenario == "historical":
            results = simulator.simulate_with_historical_params(args.simulations, args.days)
        elif args.scenario == "conservative":
            results = simulator.simulate_conservative_scenario(args.simulations, args.days)
        elif args.scenario == "aggressive":
            results = simulator.simulate_aggressive_scenario(args.simulations, args.days)
        elif args.scenario == "stress":
            results = simulator.simulate_stress_test(args.simulations, args.days)
        
        # Analyze results
        analysis = simulator.analyze_results('gbm')
        
        print(f"\nSimulation Results ({args.scenario.title()} Scenario):")
        print("-" * 40)
        print(f"Initial Price: ${simulator.initial_price:.2f}")
        print(f"Mean Final Price: ${analysis['mean_final_price']:.2f}")
        print(f"Expected Return: {analysis['total_return_mean']:.1%}")
        print(f"Return Volatility: {analysis['total_return_std']:.1%}")
        print(f"Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
        print(f"Value at Risk (95%): ${analysis['var_95']:.2f}")
        print(f"Conditional VaR (95%): ${analysis['cvar_95']:.2f}")
        
        # Ask about plotting
        try:
            plot_choice = input("\nWould you like to see visualizations? (y/n): ").lower().strip()
            if plot_choice in ['y', 'yes']:
                simulator.plot_historical_vs_simulation()
        except KeyboardInterrupt:
            print("\nSkipping visualizations...")
        
        print(f"\nSimulation completed successfully for {args.ticker}!")
        
    except Exception as e:
        print(f"Error running simulation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
