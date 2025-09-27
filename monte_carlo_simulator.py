#!/usr/bin/env python3
"""
Monte Carlo Stock Price Simulator

This script provides a comprehensive framework for running Monte Carlo simulations
on stock prices, incorporating various economic factors like inflation, volatility,
dividend yields, and market conditions.

Author: AI Assistant
Date: 2024
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class MonteCarloStockSimulator:
    """
    A comprehensive Monte Carlo simulator for stock price modeling.
    
    Features:
    - Multiple simulation scenarios
    - Inflation adjustment
    - Volatility modeling
    - Dividend yield consideration
    - Market regime changes
    - Statistical analysis and visualization
    """
    
    def __init__(self, initial_price: float = 100.0, risk_free_rate: float = 0.02):
        """
        Initialize the Monte Carlo simulator.
        
        Args:
            initial_price: Starting stock price
            risk_free_rate: Risk-free interest rate (annual)
        """
        self.initial_price = initial_price
        self.risk_free_rate = risk_free_rate
        self.simulations = {}
        self.results = {}
        
    def geometric_brownian_motion(
        self,
        n_simulations: int = 1000,
        n_days: int = 252,
        volatility: float = 0.2,
        drift: float = None,
        dividend_yield: float = 0.0,
        inflation_rate: float = 0.0
    ) -> pd.DataFrame:
        """
        Simulate stock prices using Geometric Brownian Motion.
        
        Args:
            n_simulations: Number of simulation paths
            n_days: Number of trading days to simulate
            volatility: Annual volatility (standard deviation)
            drift: Expected return (if None, uses risk-free rate)
            dividend_yield: Annual dividend yield
            inflation_rate: Annual inflation rate
            
        Returns:
            DataFrame with simulation results
        """
        if drift is None:
            drift = self.risk_free_rate
            
        # Adjust drift for inflation
        real_drift = drift - inflation_rate
        
        # Time step (daily)
        dt = 1/252
        
        # Generate random shocks
        np.random.seed(42)  # For reproducibility
        random_shocks = np.random.normal(0, 1, (n_simulations, n_days))
        
        # Calculate price paths
        price_paths = np.zeros((n_simulations, n_days + 1))
        price_paths[:, 0] = self.initial_price
        
        for t in range(1, n_days + 1):
            # GBM formula: S_t = S_{t-1} * exp((μ - σ²/2) * dt + σ * √dt * Z_t)
            price_paths[:, t] = price_paths[:, t-1] * np.exp(
                (real_drift - dividend_yield - volatility**2/2) * dt + 
                volatility * np.sqrt(dt) * random_shocks[:, t-1]
            )
        
        # Create DataFrame
        dates = pd.date_range(start=datetime.now(), periods=n_days + 1, freq='D')
        simulation_df = pd.DataFrame(price_paths.T, index=dates)
        simulation_df.columns = [f'Simulation_{i+1}' for i in range(n_simulations)]
        
        # Store simulation parameters
        self.simulations['gbm'] = {
            'n_simulations': n_simulations,
            'n_days': n_days,
            'volatility': volatility,
            'drift': real_drift,
            'dividend_yield': dividend_yield,
            'inflation_rate': inflation_rate,
            'data': simulation_df
        }
        
        return simulation_df
    
    def jump_diffusion_model(
        self,
        n_simulations: int = 1000,
        n_days: int = 252,
        volatility: float = 0.2,
        drift: float = None,
        jump_intensity: float = 0.1,
        jump_mean: float = 0.0,
        jump_std: float = 0.3,
        inflation_rate: float = 0.0
    ) -> pd.DataFrame:
        """
        Simulate stock prices using Jump Diffusion model.
        
        Args:
            n_simulations: Number of simulation paths
            n_days: Number of trading days to simulate
            volatility: Annual volatility
            drift: Expected return
            jump_intensity: Rate of jumps per year
            jump_mean: Mean jump size
            jump_std: Standard deviation of jump sizes
            inflation_rate: Annual inflation rate
            
        Returns:
            DataFrame with simulation results
        """
        if drift is None:
            drift = self.risk_free_rate
            
        real_drift = drift - inflation_rate
        dt = 1/252
        
        # Generate random shocks
        np.random.seed(42)
        random_shocks = np.random.normal(0, 1, (n_simulations, n_days))
        
        # Generate jump events
        jump_events = np.random.poisson(jump_intensity * dt, (n_simulations, n_days))
        jump_sizes = np.random.normal(jump_mean, jump_std, (n_simulations, n_days))
        
        # Calculate price paths
        price_paths = np.zeros((n_simulations, n_days + 1))
        price_paths[:, 0] = self.initial_price
        
        for t in range(1, n_days + 1):
            # Jump diffusion: S_t = S_{t-1} * exp((μ - σ²/2) * dt + σ * √dt * Z_t + J_t)
            price_paths[:, t] = price_paths[:, t-1] * np.exp(
                (real_drift - volatility**2/2) * dt + 
                volatility * np.sqrt(dt) * random_shocks[:, t-1] +
                jump_events[:, t-1] * jump_sizes[:, t-1]
            )
        
        # Create DataFrame
        dates = pd.date_range(start=datetime.now(), periods=n_days + 1, freq='D')
        simulation_df = pd.DataFrame(price_paths.T, index=dates)
        simulation_df.columns = [f'Simulation_{i+1}' for i in range(n_simulations)]
        
        # Store simulation parameters
        self.simulations['jump_diffusion'] = {
            'n_simulations': n_simulations,
            'n_days': n_days,
            'volatility': volatility,
            'drift': real_drift,
            'jump_intensity': jump_intensity,
            'jump_mean': jump_mean,
            'jump_std': jump_std,
            'inflation_rate': inflation_rate,
            'data': simulation_df
        }
        
        return simulation_df
    
    def regime_switching_model(
        self,
        n_simulations: int = 1000,
        n_days: int = 252,
        volatility_low: float = 0.15,
        volatility_high: float = 0.35,
        drift_low: float = 0.05,
        drift_high: float = 0.15,
        transition_prob: float = 0.1,
        inflation_rate: float = 0.0
    ) -> pd.DataFrame:
        """
        Simulate stock prices using Regime Switching model.
        
        Args:
            n_simulations: Number of simulation paths
            n_days: Number of trading days to simulate
            volatility_low: Volatility in low volatility regime
            volatility_high: Volatility in high volatility regime
            drift_low: Drift in low volatility regime
            drift_high: Drift in high volatility regime
            transition_prob: Probability of regime change
            inflation_rate: Annual inflation rate
            
        Returns:
            DataFrame with simulation results
        """
        dt = 1/252
        
        # Generate random shocks
        np.random.seed(42)
        random_shocks = np.random.normal(0, 1, (n_simulations, n_days))
        regime_changes = np.random.binomial(1, transition_prob, (n_simulations, n_days))
        
        # Calculate price paths
        price_paths = np.zeros((n_simulations, n_days + 1))
        price_paths[:, 0] = self.initial_price
        
        # Initialize regime (0 = low volatility, 1 = high volatility)
        current_regime = np.zeros(n_simulations, dtype=int)
        
        for t in range(1, n_days + 1):
            # Update regime based on transition probability
            regime_change = regime_changes[:, t-1]
            current_regime = (current_regime + regime_change) % 2
            
            # Select parameters based on current regime
            volatility = np.where(current_regime == 0, volatility_low, volatility_high)
            drift = np.where(current_regime == 0, drift_low, drift_high)
            real_drift = drift - inflation_rate
            
            # Calculate price change
            price_paths[:, t] = price_paths[:, t-1] * np.exp(
                (real_drift - volatility**2/2) * dt + 
                volatility * np.sqrt(dt) * random_shocks[:, t-1]
            )
        
        # Create DataFrame
        dates = pd.date_range(start=datetime.now(), periods=n_days + 1, freq='D')
        simulation_df = pd.DataFrame(price_paths.T, index=dates)
        simulation_df.columns = [f'Simulation_{i+1}' for i in range(n_simulations)]
        
        # Store simulation parameters
        self.simulations['regime_switching'] = {
            'n_simulations': n_simulations,
            'n_days': n_days,
            'volatility_low': volatility_low,
            'volatility_high': volatility_high,
            'drift_low': drift_low,
            'drift_high': drift_high,
            'transition_prob': transition_prob,
            'inflation_rate': inflation_rate,
            'data': simulation_df
        }
        
        return simulation_df
    
    def analyze_results(self, simulation_name: str) -> Dict:
        """
        Analyze simulation results and calculate key statistics.
        
        Args:
            simulation_name: Name of the simulation to analyze
            
        Returns:
            Dictionary with analysis results
        """
        if simulation_name not in self.simulations:
            raise ValueError(f"Simulation '{simulation_name}' not found")
        
        data = self.simulations[simulation_name]['data']
        final_prices = data.iloc[-1]
        
        # Calculate statistics
        analysis = {
            'mean_final_price': final_prices.mean(),
            'median_final_price': final_prices.median(),
            'std_final_price': final_prices.std(),
            'min_final_price': final_prices.min(),
            'max_final_price': final_prices.max(),
            'percentile_5': np.percentile(final_prices, 5),
            'percentile_25': np.percentile(final_prices, 25),
            'percentile_75': np.percentile(final_prices, 75),
            'percentile_95': np.percentile(final_prices, 95),
            'total_return_mean': (final_prices / self.initial_price - 1).mean(),
            'total_return_std': (final_prices / self.initial_price - 1).std(),
            'sharpe_ratio': (final_prices / self.initial_price - 1).mean() / (final_prices / self.initial_price - 1).std(),
            'var_95': np.percentile(final_prices, 5),  # Value at Risk (95% confidence)
            'cvar_95': final_prices[final_prices <= np.percentile(final_prices, 5)].mean()  # Conditional VaR
        }
        
        self.results[simulation_name] = analysis
        return analysis
    
    def plot_simulation_paths(
        self, 
        simulation_name: str, 
        n_paths: int = 50,
        figsize: Tuple[int, int] = (12, 8)
    ) -> None:
        """
        Plot simulation paths.
        
        Args:
            simulation_name: Name of the simulation to plot
            n_paths: Number of paths to display
            figsize: Figure size
        """
        if simulation_name not in self.simulations:
            raise ValueError(f"Simulation '{simulation_name}' not found")
        
        data = self.simulations[simulation_name]['data']
        
        plt.figure(figsize=figsize)
        
        # Plot a subset of paths
        paths_to_plot = np.random.choice(data.columns, min(n_paths, len(data.columns)), replace=False)
        
        for path in paths_to_plot:
            plt.plot(data.index, data[path], alpha=0.3, linewidth=0.5)
        
        # Plot mean path
        mean_path = data.mean(axis=1)
        plt.plot(data.index, mean_path, 'r-', linewidth=2, label='Mean Path')
        
        plt.title(f'Monte Carlo Simulation Paths - {simulation_name.title()}')
        plt.xlabel('Date')
        plt.ylabel('Stock Price')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    def plot_distribution(
        self, 
        simulation_name: str, 
        figsize: Tuple[int, int] = (12, 6)
    ) -> None:
        """
        Plot distribution of final prices.
        
        Args:
            simulation_name: Name of the simulation to plot
            figsize: Figure size
        """
        if simulation_name not in self.simulations:
            raise ValueError(f"Simulation '{simulation_name}' not found")
        
        data = self.simulations[simulation_name]['data']
        final_prices = data.iloc[-1]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
        
        # Histogram
        ax1.hist(final_prices, bins=50, alpha=0.7, edgecolor='black')
        ax1.axvline(final_prices.mean(), color='red', linestyle='--', label=f'Mean: ${final_prices.mean():.2f}')
        ax1.axvline(final_prices.median(), color='green', linestyle='--', label=f'Median: ${final_prices.median():.2f}')
        ax1.set_xlabel('Final Price')
        ax1.set_ylabel('Frequency')
        ax1.set_title(f'Distribution of Final Prices - {simulation_name.title()}')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Box plot
        ax2.boxplot(final_prices, vert=True)
        ax2.set_ylabel('Final Price')
        ax2.set_title(f'Box Plot of Final Prices - {simulation_name.title()}')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def compare_scenarios(self, scenario_names: List[str]) -> pd.DataFrame:
        """
        Compare multiple simulation scenarios.
        
        Args:
            scenario_names: List of simulation names to compare
            
        Returns:
            DataFrame with comparison results
        """
        comparison_data = []
        
        for name in scenario_names:
            if name in self.results:
                analysis = self.results[name]
                comparison_data.append({
                    'Scenario': name,
                    'Mean Final Price': analysis['mean_final_price'],
                    'Std Final Price': analysis['std_final_price'],
                    'Min Final Price': analysis['min_final_price'],
                    'Max Final Price': analysis['max_final_price'],
                    '5th Percentile': analysis['percentile_5'],
                    '95th Percentile': analysis['percentile_95'],
                    'Mean Return': analysis['total_return_mean'],
                    'Sharpe Ratio': analysis['sharpe_ratio'],
                    'VaR (95%)': analysis['var_95']
                })
        
        return pd.DataFrame(comparison_data)
    
    def export_results(self, simulation_name: str, filename: str = None) -> None:
        """
        Export simulation results to CSV.
        
        Args:
            simulation_name: Name of the simulation to export
            filename: Output filename (optional)
        """
        if simulation_name not in self.simulations:
            raise ValueError(f"Simulation '{simulation_name}' not found")
        
        if filename is None:
            filename = f"{simulation_name}_simulation_results.csv"
        
        data = self.simulations[simulation_name]['data']
        data.to_csv(filename)
        print(f"Results exported to {filename}")


def main():
    """
    Example usage of the Monte Carlo Stock Simulator.
    """
    print("Monte Carlo Stock Price Simulator")
    print("=" * 40)
    
    # Initialize simulator
    simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)
    
    # Scenario 1: Basic GBM with low volatility
    print("\n1. Running Basic GBM Simulation (Low Volatility)...")
    gbm_low_vol = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=252,
        volatility=0.15,
        drift=0.08,
        inflation_rate=0.02
    )
    analysis_low_vol = simulator.analyze_results('gbm')
    
    # Scenario 2: GBM with high volatility
    print("2. Running GBM Simulation (High Volatility)...")
    gbm_high_vol = simulator.geometric_brownian_motion(
        n_simulations=1000,
        n_days=252,
        volatility=0.35,
        drift=0.08,
        inflation_rate=0.02
    )
    analysis_high_vol = simulator.analyze_results('gbm')
    
    # Scenario 3: Jump Diffusion
    print("3. Running Jump Diffusion Simulation...")
    jump_diff = simulator.jump_diffusion_model(
        n_simulations=1000,
        n_days=252,
        volatility=0.20,
        jump_intensity=0.1,
        jump_mean=0.0,
        jump_std=0.3,
        inflation_rate=0.02
    )
    analysis_jump = simulator.analyze_results('jump_diffusion')
    
    # Scenario 4: Regime Switching
    print("4. Running Regime Switching Simulation...")
    regime_switch = simulator.regime_switching_model(
        n_simulations=1000,
        n_days=252,
        volatility_low=0.15,
        volatility_high=0.35,
        drift_low=0.05,
        drift_high=0.15,
        transition_prob=0.1,
        inflation_rate=0.02
    )
    analysis_regime = simulator.analyze_results('regime_switching')
    
    # Display results
    print("\n" + "=" * 60)
    print("SIMULATION RESULTS SUMMARY")
    print("=" * 60)
    
    scenarios = ['gbm', 'jump_diffusion', 'regime_switching']
    comparison_df = simulator.compare_scenarios(scenarios)
    print(comparison_df.to_string(index=False, float_format='%.2f'))
    
    # Plot results
    print("\nGenerating visualizations...")
    simulator.plot_simulation_paths('gbm', n_paths=50)
    simulator.plot_distribution('gbm')
    
    # Export results
    simulator.export_results('gbm', 'gbm_simulation_results.csv')
    
    print("\nSimulation completed successfully!")
    print("Check the generated plots and CSV files for detailed results.")


if __name__ == "__main__":
    main()
