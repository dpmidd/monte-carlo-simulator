#!/usr/bin/env python3
"""
Ticker-based Monte Carlo Stock Price Simulator

This script allows you to run Monte Carlo simulations using real ticker data
as input parameters, such as historical volatility and returns.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import yfinance as yf
from monte_carlo_simulator import MonteCarloStockSimulator
import warnings
warnings.filterwarnings('ignore')

class TickerMonteCarloSimulator(MonteCarloStockSimulator):
    """
    Enhanced Monte Carlo simulator that can work with real ticker data.
    """
    
    def __init__(self, ticker: str = None, initial_price: float = None, risk_free_rate: float = 0.03):
        """
        Initialize the ticker-based simulator.
        
        Args:
            ticker: Stock ticker symbol (e.g., 'VTWAX')
            initial_price: Starting price (if None, fetches current price)
            risk_free_rate: Risk-free interest rate
        """
        self.ticker = ticker
        self.ticker_data = None
        self.historical_stats = {}
        
        if ticker:
            self._fetch_ticker_data()
            if initial_price is None:
                initial_price = self.ticker_data['Close'].iloc[-1] if self.ticker_data is not None else 100.0
        
        super().__init__(initial_price=initial_price, risk_free_rate=risk_free_rate)
    
    def _fetch_ticker_data(self, period: str = "2y"):
        """
        Fetch historical data for the ticker.
        
        Args:
            period: Data period ('1y', '2y', '5y', 'max')
        """
        try:
            print(f"Fetching data for {self.ticker}...")
            ticker_obj = yf.Ticker(self.ticker)
            self.ticker_data = ticker_obj.history(period=period)
            
            if self.ticker_data.empty:
                print(f"Warning: No data found for {self.ticker}")
                return
            
            print(f"✓ Fetched {len(self.ticker_data)} days of data")
            self._calculate_historical_stats()
            
        except Exception as e:
            print(f"Error fetching data for {self.ticker}: {e}")
            self.ticker_data = None
    
    def _calculate_historical_stats(self):
        """Calculate historical statistics from ticker data."""
        if self.ticker_data is None or self.ticker_data.empty:
            return
        
        # Calculate daily returns
        returns = self.ticker_data['Close'].pct_change().dropna()
        
        # Calculate annual statistics
        trading_days_per_year = 252
        self.historical_stats = {
            'annual_volatility': returns.std() * np.sqrt(trading_days_per_year),
            'annual_return': returns.mean() * trading_days_per_year,
            'sharpe_ratio': (returns.mean() * trading_days_per_year) / (returns.std() * np.sqrt(trading_days_per_year)),
            'max_drawdown': self._calculate_max_drawdown(),
            'current_price': self.ticker_data['Close'].iloc[-1],
            'price_range': {
                'min': self.ticker_data['Close'].min(),
                'max': self.ticker_data['Close'].max()
            },
            'data_period': f"{self.ticker_data.index[0].strftime('%Y-%m-%d')} to {self.ticker_data.index[-1].strftime('%Y-%m-%d')}"
        }
    
    def _calculate_max_drawdown(self):
        """Calculate maximum drawdown from historical data."""
        if self.ticker_data is None or self.ticker_data.empty:
            return 0
        
        cumulative = (1 + self.ticker_data['Close'].pct_change()).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        return drawdown.min()
    
    def get_historical_summary(self):
        """Get a summary of historical statistics."""
        if not self.historical_stats:
            return "No historical data available"
        
        summary = f"""
Historical Statistics for {self.ticker}:
{'=' * 40}
Current Price: ${self.historical_stats['current_price']:.2f}
Data Period: {self.historical_stats['data_period']}
Annual Volatility: {self.historical_stats['annual_volatility']:.1%}
Annual Return: {self.historical_stats['annual_return']:.1%}
Sharpe Ratio: {self.historical_stats['sharpe_ratio']:.2f}
Max Drawdown: {self.historical_stats['max_drawdown']:.1%}
Price Range: ${self.historical_stats['price_range']['min']:.2f} - ${self.historical_stats['price_range']['max']:.2f}
"""
        return summary
    
    def simulate_with_historical_params(self, n_simulations: int = 1000, n_days: int = 252):
        """
        Run simulation using historical parameters from the ticker.
        
        Args:
            n_simulations: Number of simulation paths
            n_days: Number of trading days to simulate
            
        Returns:
            DataFrame with simulation results
        """
        if not self.historical_stats:
            print("No historical data available. Using default parameters.")
            return self.geometric_brownian_motion(n_simulations=n_simulations, n_days=n_days)
        
        # Use historical volatility and return
        volatility = self.historical_stats['annual_volatility']
        drift = self.historical_stats['annual_return']
        
        print(f"Using historical parameters:")
        print(f"  Volatility: {volatility:.1%}")
        print(f"  Expected Return: {drift:.1%}")
        
        return self.geometric_brownian_motion(
            n_simulations=n_simulations,
            n_days=n_days,
            volatility=volatility,
            drift=drift,
            inflation_rate=0.02  # Assume 2% inflation
        )
    
    def simulate_conservative_scenario(self, n_simulations: int = 1000, n_days: int = 252):
        """Run a conservative simulation (lower volatility, moderate return)."""
        if not self.historical_stats:
            volatility = 0.15
            drift = 0.08
        else:
            # Use 80% of historical volatility and 60% of historical return
            volatility = self.historical_stats['annual_volatility'] * 0.8
            drift = self.historical_stats['annual_return'] * 0.6
        
        print(f"Conservative scenario:")
        print(f"  Volatility: {volatility:.1%}")
        print(f"  Expected Return: {drift:.1%}")
        
        return self.geometric_brownian_motion(
            n_simulations=n_simulations,
            n_days=n_days,
            volatility=volatility,
            drift=drift,
            inflation_rate=0.02
        )
    
    def simulate_aggressive_scenario(self, n_simulations: int = 1000, n_days: int = 252):
        """Run an aggressive simulation (higher volatility, higher return)."""
        if not self.historical_stats:
            volatility = 0.35
            drift = 0.15
        else:
            # Use 120% of historical volatility and 140% of historical return
            volatility = self.historical_stats['annual_volatility'] * 1.2
            drift = self.historical_stats['annual_return'] * 1.4
        
        print(f"Aggressive scenario:")
        print(f"  Volatility: {volatility:.1%}")
        print(f"  Expected Return: {drift:.1%}")
        
        return self.geometric_brown_motion(
            n_simulations=n_simulations,
            n_days=n_days,
            volatility=volatility,
            drift=drift,
            inflation_rate=0.02
        )
    
    def simulate_stress_test(self, n_simulations: int = 1000, n_days: int = 252):
        """Run a stress test simulation (market crash scenario)."""
        if not self.historical_stats:
            volatility = 0.4
            drift = -0.1
        else:
            # Use 150% of historical volatility and negative return
            volatility = self.historical_stats['annual_volatility'] * 1.5
            drift = -0.05  # -5% annual return
        
        print(f"Stress test scenario:")
        print(f"  Volatility: {volatility:.1%}")
        print(f"  Expected Return: {drift:.1%}")
        
        return self.geometric_brownian_motion(
            n_simulations=n_simulations,
            n_days=n_days,
            volatility=volatility,
            drift=drift,
            inflation_rate=0.02
        )
    
    def plot_historical_vs_simulation(self, simulation_name: str = 'gbm', n_paths: int = 50):
        """Plot historical data alongside simulation results."""
        if self.ticker_data is None or simulation_name not in self.simulations:
            print("No data available for plotting")
            return
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        # Plot historical data
        ax1.plot(self.ticker_data.index, self.ticker_data['Close'], 'b-', linewidth=2, label=f'{self.ticker} Historical')
        ax1.set_title(f'{self.ticker} Historical Price Data')
        ax1.set_ylabel('Price ($)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot simulation results
        sim_data = self.simulations[simulation_name]['data']
        paths_to_plot = np.random.choice(sim_data.columns, min(n_paths, len(sim_data.columns)), replace=False)
        
        for path in paths_to_plot:
            ax2.plot(sim_data.index, sim_data[path], alpha=0.3, linewidth=0.5, color='gray')
        
        # Plot mean path
        mean_path = sim_data.mean(axis=1)
        ax2.plot(sim_data.index, mean_path, 'r-', linewidth=2, label='Simulation Mean')
        
        ax2.set_title(f'{self.ticker} Monte Carlo Simulation')
        ax2.set_xlabel('Date')
        ax2.set_ylabel('Price ($)')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()


def run_ticker_simulation(ticker: str, scenario: str = "historical"):
    """
    Run a Monte Carlo simulation for a specific ticker.
    
    Args:
        ticker: Stock ticker symbol (e.g., 'VTWAX')
        scenario: Simulation scenario ('historical', 'conservative', 'aggressive', 'stress')
    """
    print(f"Monte Carlo Simulation for {ticker}")
    print("=" * 40)
    
    # Initialize simulator with ticker
    simulator = TickerMonteCarloSimulator(ticker=ticker)
    
    # Show historical summary
    print(simulator.get_historical_summary())
    
    # Run simulation based on scenario
    if scenario == "historical":
        results = simulator.simulate_with_historical_params()
    elif scenario == "conservative":
        results = simulator.simulate_conservative_scenario()
    elif scenario == "aggressive":
        results = simulator.simulate_aggressive_scenario()
    elif scenario == "stress":
        results = simulator.simulate_stress_test()
    else:
        print(f"Unknown scenario: {scenario}")
        return
    
    # Analyze results
    analysis = simulator.analyze_results('gbm')
    
    print(f"\nSimulation Results ({scenario.title()} Scenario):")
    print("-" * 40)
    print(f"Initial Price: ${simulator.initial_price:.2f}")
    print(f"Mean Final Price: ${analysis['mean_final_price']:.2f}")
    print(f"Expected Return: {analysis['total_return_mean']:.1%}")
    print(f"Return Volatility: {analysis['total_return_std']:.1%}")
    print(f"Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${analysis['var_95']:.2f}")
    print(f"Conditional VaR (95%): ${analysis['cvar_95']:.2f}")
    
    # Plot results
    simulator.plot_historical_vs_simulation()
    
    return simulator, analysis


def main():
    """Interactive ticker simulation."""
    print("Ticker-based Monte Carlo Stock Price Simulator")
    print("=" * 50)
    
    # Get ticker from user
    ticker = input("Enter ticker symbol (e.g., VTWAX, AAPL, SPY): ").strip().upper()
    if not ticker:
        ticker = "VTWAX"
        print(f"Using default ticker: {ticker}")
    
    # Get scenario
    print("\nChoose simulation scenario:")
    print("1. Historical (use actual historical parameters)")
    print("2. Conservative (lower volatility, moderate return)")
    print("3. Aggressive (higher volatility, higher return)")
    print("4. Stress Test (market crash scenario)")
    
    scenario_choice = input("Enter choice (1-4, default: 1): ").strip()
    scenario_map = {"1": "historical", "2": "conservative", "3": "aggressive", "4": "stress"}
    scenario = scenario_map.get(scenario_choice, "historical")
    
    # Run simulation
    try:
        simulator, analysis = run_ticker_simulation(ticker, scenario)
        print(f"\nSimulation completed successfully for {ticker}!")
    except Exception as e:
        print(f"Error running simulation: {e}")


if __name__ == "__main__":
    main()
