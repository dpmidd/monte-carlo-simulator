# Monte Carlo Stock Price Simulator

A comprehensive Python framework for running Monte Carlo simulations on stock prices, incorporating various economic factors like inflation, volatility, dividend yields, and market conditions.

## Features

- **Multiple Simulation Models**:
  - Geometric Brownian Motion (GBM)
  - Jump Diffusion Model
  - Regime Switching Model

- **Economic Factors**:
  - Inflation adjustment
  - Volatility modeling
  - Dividend yield consideration
  - Market regime changes

- **Analysis & Visualization**:
  - Statistical analysis of results
  - Price path visualization
  - Distribution analysis
  - Scenario comparison
  - Risk metrics (VaR, CVaR, Sharpe ratio)

- **Data Export**:
  - CSV export of simulation results
  - Pandas DataFrame integration

## Installation

1. Clone or download the repository
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from monte_carlo_simulator import MonteCarloStockSimulator

# Initialize simulator
simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)

# Run a basic simulation
results = simulator.geometric_brownian_motion(
    n_simulations=1000,
    n_days=252,
    volatility=0.2,
    drift=0.08,
    inflation_rate=0.02
)

# Analyze results
analysis = simulator.analyze_results('gbm')
print(f"Expected return: {analysis['total_return_mean']:.1%}")
print(f"Sharpe ratio: {analysis['sharpe_ratio']:.2f}")

# Visualize results
simulator.plot_simulation_paths('gbm')
simulator.plot_distribution('gbm')
```

### Running Examples

```bash
# Run the main simulator with example scenarios
python monte_carlo_simulator.py

# Run detailed examples
python example_usage.py
```

## Simulation Models

### 1. Geometric Brownian Motion (GBM)

The most common model for stock price simulation, based on the Black-Scholes framework.

```python
simulator.geometric_brownian_motion(
    n_simulations=1000,
    n_days=252,
    volatility=0.2,        # Annual volatility
    drift=0.08,            # Expected annual return
    dividend_yield=0.02,   # Annual dividend yield
    inflation_rate=0.03    # Annual inflation rate
)
```

### 2. Jump Diffusion Model

Incorporates sudden price jumps (market crashes, news events).

```python
simulator.jump_diffusion_model(
    n_simulations=1000,
    n_days=252,
    volatility=0.2,
    jump_intensity=0.1,    # Rate of jumps per year
    jump_mean=0.0,         # Mean jump size
    jump_std=0.3,          # Jump volatility
    inflation_rate=0.03
)
```

### 3. Regime Switching Model

Models different market regimes (bull/bear markets).

```python
simulator.regime_switching_model(
    n_simulations=1000,
    n_days=252,
    volatility_low=0.15,   # Bull market volatility
    volatility_high=0.35,  # Bear market volatility
    drift_low=0.12,        # Bull market return
    drift_high=-0.05,      # Bear market return
    transition_prob=0.1,   # Probability of regime change
    inflation_rate=0.03
)
```

## Analysis Features

### Statistical Analysis

The simulator provides comprehensive statistical analysis:

- Mean, median, standard deviation
- Percentiles (5th, 25th, 75th, 95th)
- Risk metrics (VaR, CVaR, Sharpe ratio)
- Return analysis

### Visualization

- **Price Paths**: Plot multiple simulation paths
- **Distribution**: Histogram and box plot of final prices
- **Comparison**: Side-by-side scenario comparison

### Data Export

Export simulation results to CSV:

```python
simulator.export_results('gbm', 'my_simulation_results.csv')
```

## Example Scenarios

### Conservative Stock
- Low volatility (15%)
- Moderate growth (8%)
- Dividend yield (2%)

### Growth Stock
- High volatility (35%)
- High growth (15%)
- No dividends

### Tech Stock
- Very high volatility (40%)
- Very high growth (20%)
- No dividends

### Market Crash Scenario
- Jump diffusion model
- Negative jump bias
- Higher volatility

## Parameters Explained

- **n_simulations**: Number of simulation paths to generate
- **n_days**: Number of trading days to simulate
- **volatility**: Annual volatility (standard deviation of returns)
- **drift**: Expected annual return
- **dividend_yield**: Annual dividend yield
- **inflation_rate**: Annual inflation rate (adjusts real returns)
- **jump_intensity**: Rate of jumps per year (jump diffusion)
- **jump_mean**: Mean jump size (jump diffusion)
- **jump_std**: Standard deviation of jump sizes (jump diffusion)
- **transition_prob**: Probability of regime change per day (regime switching)

## Risk Metrics

- **Value at Risk (VaR)**: Maximum expected loss at 95% confidence
- **Conditional VaR (CVaR)**: Expected loss beyond VaR threshold
- **Sharpe Ratio**: Risk-adjusted return measure
- **Percentiles**: Distribution analysis of outcomes

## Requirements

- Python 3.7+
- numpy
- pandas
- matplotlib
- seaborn
- scipy

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## Disclaimer

This simulator is for educational and research purposes only. It should not be used as the sole basis for investment decisions. Past performance does not guarantee future results, and all investments carry risk.
