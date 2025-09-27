#!/usr/bin/env python3
"""
Long-term Monte Carlo Stock Price Simulator

This script extends the Monte Carlo simulator to support long-term projections
up to 30+ years, with features specifically designed for retirement planning
and long-term investment analysis.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import yfinance as yf
from monte_carlo_simulator import MonteCarloStockSimulator
import warnings
warnings.filterwarnings('ignore')

class LongTermMonteCarloSimulator(MonteCarloStockSimulator):
    """
    Extended Monte Carlo simulator for long-term projections (up to 30+ years).
    """
    
    def __init__(self, ticker: str = None, initial_price: float = None, risk_free_rate: float = 0.03):
        """
        Initialize the long-term simulator.
        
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
    
    def _fetch_ticker_data(self, period: str = "max"):
        """
        Fetch maximum available historical data for the ticker.
        
        Args:
            period: Data period ('1y', '2y', '5y', '10y', 'max')
        """
        try:
            print(f"Fetching maximum available data for {self.ticker}...")
            ticker_obj = yf.Ticker(self.ticker)
            self.ticker_data = ticker_obj.history(period=period)
            
            if self.ticker_data.empty:
                print(f"Warning: No data found for {self.ticker}")
                return
            
            print(f"✓ Fetched {len(self.ticker_data)} days of data from {self.ticker_data.index[0].strftime('%Y-%m-%d')} to {self.ticker_data.index[-1].strftime('%Y-%m-%d')}")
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
            'data_period': f"{self.ticker_data.index[0].strftime('%Y-%m-%d')} to {self.ticker_data.index[-1].strftime('%Y-%m-%d')}",
            'years_of_data': len(self.ticker_data) / trading_days_per_year
        }
    
    def _calculate_max_drawdown(self):
        """Calculate maximum drawdown from historical data."""
        if self.ticker_data is None or self.ticker_data.empty:
            return 0
        
        cumulative = (1 + self.ticker_data['Close'].pct_change()).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        return drawdown.min()
    
    def simulate_long_term(
        self,
        years: int = 30,
        n_simulations: int = 1000,
        scenario: str = "historical",
        inflation_rate: float = 0.03,
        dividend_yield: float = 0.02
    ):
        """
        Run long-term Monte Carlo simulation.
        
        Args:
            years: Number of years to simulate (up to 50)
            n_simulations: Number of simulation paths
            scenario: Simulation scenario ('historical', 'conservative', 'optimistic', 'pessimistic')
            inflation_rate: Annual inflation rate
            dividend_yield: Annual dividend yield
            
        Returns:
            DataFrame with simulation results
        """
        # Limit years to reasonable range
        years = min(max(years, 1), 50)
        n_days = years * 252  # Trading days per year
        
        print(f"Running {years}-year simulation with {n_simulations} paths...")
        print(f"Scenario: {scenario}")
        
        # Get parameters based on scenario
        if scenario == "historical" and self.historical_stats:
            volatility = self.historical_stats['annual_volatility']
            drift = self.historical_stats['annual_return']
        elif scenario == "conservative":
            if self.historical_stats:
                volatility = self.historical_stats['annual_volatility'] * 0.8
                drift = self.historical_stats['annual_return'] * 0.6
            else:
                volatility = 0.12
                drift = 0.06
        elif scenario == "optimistic":
            if self.historical_stats:
                volatility = self.historical_stats['annual_volatility'] * 1.1
                drift = self.historical_stats['annual_return'] * 1.3
            else:
                volatility = 0.25
                drift = 0.12
        elif scenario == "pessimistic":
            if self.historical_stats:
                volatility = self.historical_stats['annual_volatility'] * 1.3
                drift = self.historical_stats['annual_return'] * 0.3
            else:
                volatility = 0.30
                drift = 0.02
        else:
            # Default parameters
            volatility = 0.20
            drift = 0.08
        
        print(f"Parameters: Volatility={volatility:.1%}, Expected Return={drift:.1%}")
        
        # Run simulation
        result = self.geometric_brownian_motion(
            n_simulations=n_simulations,
            n_days=n_days,
            volatility=volatility,
            drift=drift,
            dividend_yield=dividend_yield,
            inflation_rate=inflation_rate
        )
        
        # Store the simulation with a specific name for long-term analysis
        self.simulations['long_term'] = self.simulations['gbm'].copy()
        self.simulations['long_term']['scenario'] = scenario
        self.simulations['long_term']['years'] = years
        
        return result
    
    def analyze_long_term_results(self, simulation_name: str = 'long_term'):
        """
        Analyze long-term simulation results with retirement-focused metrics.
        
        Args:
            simulation_name: Name of the simulation to analyze
            
        Returns:
            Dictionary with comprehensive analysis results
        """
        if simulation_name not in self.simulations:
            raise ValueError(f"Simulation '{simulation_name}' not found")
        
        data = self.simulations[simulation_name]['data']
        final_prices = data.iloc[-1]
        
        # Calculate years from data
        years = (len(data) - 1) / 252
        
        # Basic statistics
        analysis = {
            'years_simulated': years,
            'initial_price': self.initial_price,
            'mean_final_price': final_prices.mean(),
            'median_final_price': final_prices.median(),
            'std_final_price': final_prices.std(),
            'min_final_price': final_prices.min(),
            'max_final_price': final_prices.max(),
            'percentile_5': np.percentile(final_prices, 5),
            'percentile_10': np.percentile(final_prices, 10),
            'percentile_25': np.percentile(final_prices, 25),
            'percentile_75': np.percentile(final_prices, 75),
            'percentile_90': np.percentile(final_prices, 90),
            'percentile_95': np.percentile(final_prices, 95),
        }
        
        # Return analysis
        total_returns = (final_prices / self.initial_price - 1)
        analysis.update({
            'total_return_mean': total_returns.mean(),
            'total_return_std': total_returns.std(),
            'annualized_return_mean': (1 + total_returns.mean()) ** (1/years) - 1,
            'annualized_return_std': total_returns.std() / np.sqrt(years),
            'sharpe_ratio': total_returns.mean() / total_returns.std(),
        })
        
        # Risk metrics
        analysis.update({
            'var_95': np.percentile(final_prices, 5),
            'var_90': np.percentile(final_prices, 10),
            'cvar_95': final_prices[final_prices <= np.percentile(final_prices, 5)].mean(),
            'cvar_90': final_prices[final_prices <= np.percentile(final_prices, 10)].mean(),
            'probability_of_loss': (total_returns < 0).mean(),
            'probability_of_2x': (total_returns >= 1.0).mean(),
            'probability_of_5x': (total_returns >= 4.0).mean(),
            'probability_of_10x': (total_returns >= 9.0).mean(),
        })
        
        # Retirement planning metrics
        analysis.update({
            'retirement_4_percent_rule': analysis['percentile_10'] * 0.04,  # 4% rule from 10th percentile
            'retirement_3_percent_rule': analysis['percentile_5'] * 0.03,   # 3% rule from 5th percentile
            'retirement_5_percent_rule': analysis['percentile_25'] * 0.05,  # 5% rule from 25th percentile
        })
        
        self.results[simulation_name] = analysis
        return analysis
    
    def plot_long_term_results(self, simulation_name: str = 'long_term', n_paths: int = 100):
        """
        Plot long-term simulation results with retirement-focused visualizations.
        
        Args:
            simulation_name: Name of the simulation to plot
            n_paths: Number of paths to display
        """
        if simulation_name not in self.simulations:
            raise ValueError(f"Simulation '{simulation_name}' not found")
        
        data = self.simulations[simulation_name]['data']
        years = (len(data) - 1) / 252
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Plot 1: Price paths
        paths_to_plot = np.random.choice(data.columns, min(n_paths, len(data.columns)), replace=False)
        
        for path in paths_to_plot:
            ax1.plot(data.index, data[path], alpha=0.1, linewidth=0.5, color='blue')
        
        # Plot mean and percentiles
        mean_path = data.mean(axis=1)
        p10_path = data.quantile(0.1, axis=1)
        p90_path = data.quantile(0.9, axis=1)
        
        ax1.plot(data.index, mean_path, 'r-', linewidth=2, label='Mean')
        ax1.plot(data.index, p10_path, 'g--', linewidth=1, label='10th Percentile')
        ax1.plot(data.index, p90_path, 'g--', linewidth=1, label='90th Percentile')
        
        ax1.set_title(f'{self.ticker} - {years:.0f} Year Monte Carlo Simulation')
        ax1.set_xlabel('Date')
        ax1.set_ylabel('Price ($)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Final price distribution
        final_prices = data.iloc[-1]
        ax2.hist(final_prices, bins=50, alpha=0.7, edgecolor='black')
        ax2.axvline(final_prices.mean(), color='red', linestyle='--', label=f'Mean: ${final_prices.mean():.0f}')
        ax2.axvline(final_prices.median(), color='green', linestyle='--', label=f'Median: ${final_prices.median():.0f}')
        ax2.set_xlabel('Final Price ($)')
        ax2.set_ylabel('Frequency')
        ax2.set_title(f'Distribution of Final Prices ({years:.0f} years)')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Cumulative returns over time
        cumulative_returns = (data / self.initial_price - 1) * 100
        mean_returns = cumulative_returns.mean(axis=1)
        p10_returns = cumulative_returns.quantile(0.1, axis=1)
        p90_returns = cumulative_returns.quantile(0.9, axis=1)
        
        ax3.plot(data.index, mean_returns, 'r-', linewidth=2, label='Mean')
        ax3.fill_between(data.index, p10_returns, p90_returns, alpha=0.3, color='blue', label='10th-90th Percentile')
        ax3.set_title(f'Cumulative Returns Over Time')
        ax3.set_xlabel('Date')
        ax3.set_ylabel('Cumulative Return (%)')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: Retirement withdrawal scenarios
        analysis = self.analyze_long_term_results(simulation_name)
        withdrawal_rates = [0.03, 0.04, 0.05, 0.06, 0.07]
        withdrawal_amounts = [final_prices.quantile(0.05) * rate for rate in withdrawal_rates]
        
        ax4.bar(withdrawal_rates, withdrawal_amounts, alpha=0.7, color='green')
        ax4.set_xlabel('Withdrawal Rate (%)')
        ax4.set_ylabel('Annual Withdrawal Amount ($)')
        ax4.set_title('Safe Withdrawal Amounts (5th Percentile)')
        ax4.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for i, (rate, amount) in enumerate(zip(withdrawal_rates, withdrawal_amounts)):
            ax4.text(rate, amount, f'${amount:,.0f}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.show()
    
    def get_retirement_summary(self, simulation_name: str = 'long_term'):
        """
        Get a retirement-focused summary of the simulation results.
        
        Args:
            simulation_name: Name of the simulation to analyze
            
        Returns:
            String with retirement planning summary
        """
        analysis = self.analyze_long_term_results(simulation_name)
        
        summary = f"""
RETIREMENT PLANNING SUMMARY - {self.ticker}
{'=' * 50}
Time Horizon: {analysis['years_simulated']:.0f} years
Initial Investment: ${analysis['initial_price']:,.2f}

FINAL PORTFOLIO VALUE (after {analysis['years_simulated']:.0f} years):
  Mean Value: ${analysis['mean_final_price']:,.2f}
  Median Value: ${analysis['median_final_price']:,.2f}
  10th Percentile: ${analysis['percentile_10']:,.2f}
  90th Percentile: ${analysis['percentile_90']:,.2f}

ANNUALIZED RETURNS:
  Mean Annual Return: {analysis['annualized_return_mean']:.1%}
  Volatility: {analysis['annualized_return_std']:.1%}
  Sharpe Ratio: {analysis['sharpe_ratio']:.2f}

PROBABILITY ANALYSIS:
  Chance of Loss: {analysis['probability_of_loss']:.1%}
  Chance of 2x Return: {analysis['probability_of_2x']:.1%}
  Chance of 5x Return: {analysis['probability_of_5x']:.1%}
  Chance of 10x Return: {analysis['probability_of_10x']:.1%}

SAFE WITHDRAWAL RATES (based on final portfolio value):
  3% Rule: ${analysis['retirement_3_percent_rule']:,.0f}/year (5th percentile)
  4% Rule: ${analysis['retirement_4_percent_rule']:,.0f}/year (10th percentile)
  5% Rule: ${analysis['retirement_5_percent_rule']:,.0f}/year (25th percentile)

RISK METRICS:
  Value at Risk (95%): ${analysis['var_95']:,.2f}
  Value at Risk (90%): ${analysis['var_90']:,.2f}
  Conditional VaR (95%): ${analysis['cvar_95']:,.2f}
"""
        return summary


def run_long_term_simulation(ticker: str, years: int = 30, scenario: str = "historical"):
    """
    Run a long-term Monte Carlo simulation for a specific ticker.
    
    Args:
        ticker: Stock ticker symbol (e.g., 'VTWAX')
        years: Number of years to simulate (1-50)
        scenario: Simulation scenario ('historical', 'conservative', 'optimistic', 'pessimistic')
    """
    print(f"Long-term Monte Carlo Simulation for {ticker}")
    print(f"Time Horizon: {years} years")
    print(f"Scenario: {scenario}")
    print("=" * 50)
    
    # Initialize simulator
    simulator = LongTermMonteCarloSimulator(ticker=ticker)
    
    # Show historical summary
    if simulator.historical_stats:
        print(simulator.get_retirement_summary())
    
    # Run simulation
    results = simulator.simulate_long_term(
        years=years,
        n_simulations=1000,
        scenario=scenario
    )
    
    # Analyze results
    analysis = simulator.analyze_long_term_results('gbm')
    
    # Show retirement summary
    print(simulator.get_retirement_summary('gbm'))
    
    # Ask about plotting
    try:
        plot_choice = input("\nWould you like to see visualizations? (y/n): ").lower().strip()
        if plot_choice in ['y', 'yes']:
            simulator.plot_long_term_results('gbm')
    except KeyboardInterrupt:
        print("\nSkipping visualizations...")
    
    return simulator, analysis


def main():
    """Interactive long-term simulation."""
    print("Long-term Monte Carlo Stock Price Simulator")
    print("=" * 50)
    
    # Get ticker from user
    ticker = input("Enter ticker symbol (e.g., VTWAX, AAPL, SPY): ").strip().upper()
    if not ticker:
        ticker = "VTWAX"
        print(f"Using default ticker: {ticker}")
    
    # Get years
    try:
        years = int(input("Enter number of years to simulate (1-50, default: 30): ").strip() or "30")
        years = min(max(years, 1), 50)
    except ValueError:
        years = 30
        print(f"Using default years: {years}")
    
    # Get scenario
    print("\nChoose simulation scenario:")
    print("1. Historical (use actual historical parameters)")
    print("2. Conservative (lower volatility, moderate return)")
    print("3. Optimistic (higher volatility, higher return)")
    print("4. Pessimistic (higher volatility, lower return)")
    
    scenario_choice = input("Enter choice (1-4, default: 1): ").strip()
    scenario_map = {"1": "historical", "2": "conservative", "3": "optimistic", "4": "pessimistic"}
    scenario = scenario_map.get(scenario_choice, "historical")
    
    # Run simulation
    try:
        simulator, analysis = run_long_term_simulation(ticker, years, scenario)
        print(f"\nLong-term simulation completed successfully for {ticker}!")
    except Exception as e:
        print(f"Error running simulation: {e}")


if __name__ == "__main__":
    main()
