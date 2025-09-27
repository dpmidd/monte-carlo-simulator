# Simulation Arguments Guide

This guide shows all the arguments you need to pass for different types of Monte Carlo simulations.

## Quick Reference

### 1. Geometric Brownian Motion (GBM)
```python
simulator.geometric_brownian_motion(
    n_simulations=1000,    # Number of simulation paths
    n_days=252,            # Number of trading days
    volatility=0.2,        # Annual volatility (0.0-1.0)
    drift=0.08,            # Expected annual return
    dividend_yield=0.02,   # Annual dividend yield
    inflation_rate=0.03    # Annual inflation rate
)
```

### 2. Jump Diffusion Model
```python
simulator.jump_diffusion_model(
    n_simulations=1000,    # Number of simulation paths
    n_days=252,            # Number of trading days
    volatility=0.2,        # Annual volatility
    drift=0.08,            # Expected annual return
    jump_intensity=0.1,    # Rate of jumps per year
    jump_mean=0.0,         # Mean jump size
    jump_std=0.3,          # Standard deviation of jump sizes
    inflation_rate=0.03    # Annual inflation rate
)
```

### 3. Regime Switching Model
```python
simulator.regime_switching_model(
    n_simulations=1000,    # Number of simulation paths
    n_days=252,            # Number of trading days
    volatility_low=0.15,   # Volatility in low volatility regime
    volatility_high=0.35,  # Volatility in high volatility regime
    drift_low=0.12,        # Drift in low volatility regime
    drift_high=-0.05,      # Drift in high volatility regime
    transition_prob=0.1,   # Probability of regime change per day
    inflation_rate=0.03    # Annual inflation rate
)
```

## Detailed Parameter Descriptions

### Common Parameters (All Models)

| Parameter | Type | Default | Range | Description |
|-----------|------|---------|-------|-------------|
| `n_simulations` | int | 1000 | 1-10000+ | Number of simulation paths to generate |
| `n_days` | int | 252 | 1-1000+ | Number of trading days to simulate |
| `inflation_rate` | float | 0.0 | 0.0-0.5 | Annual inflation rate (adjusts real returns) |

### Geometric Brownian Motion Parameters

| Parameter | Type | Default | Range | Description |
|-----------|------|---------|-------|-------------|
| `volatility` | float | 0.2 | 0.0-1.0 | Annual volatility (standard deviation of returns) |
| `drift` | float | risk_free_rate | -1.0-1.0 | Expected annual return |
| `dividend_yield` | float | 0.0 | 0.0-0.5 | Annual dividend yield |

### Jump Diffusion Parameters

| Parameter | Type | Default | Range | Description |
|-----------|------|---------|-------|-------------|
| `volatility` | float | 0.2 | 0.0-1.0 | Annual volatility |
| `drift` | float | risk_free_rate | -1.0-1.0 | Expected annual return |
| `jump_intensity` | float | 0.1 | 0.0-10.0 | Rate of jumps per year |
| `jump_mean` | float | 0.0 | -1.0-1.0 | Mean jump size |
| `jump_std` | float | 0.3 | 0.0-1.0 | Standard deviation of jump sizes |

### Regime Switching Parameters

| Parameter | Type | Default | Range | Description |
|-----------|------|---------|-------|-------------|
| `volatility_low` | float | 0.15 | 0.0-1.0 | Volatility in low volatility regime |
| `volatility_high` | float | 0.35 | 0.0-1.0 | Volatility in high volatility regime |
| `drift_low` | float | 0.12 | -1.0-1.0 | Drift in low volatility regime |
| `drift_high` | float | -0.05 | -1.0-1.0 | Drift in high volatility regime |
| `transition_prob` | float | 0.1 | 0.0-1.0 | Probability of regime change per day |

## Example Scenarios

### Conservative Blue-Chip Stock
```python
# Low volatility, moderate growth, dividends
simulator.geometric_brownian_motion(
    n_simulations=1000,
    n_days=252,
    volatility=0.15,        # Low volatility
    drift=0.08,             # Moderate growth
    dividend_yield=0.03,    # 3% dividend yield
    inflation_rate=0.02
)
```

### Growth Stock
```python
# High volatility, high growth, no dividends
simulator.geometric_brownian_motion(
    n_simulations=1000,
    n_days=252,
    volatility=0.35,        # High volatility
    drift=0.15,             # High growth
    dividend_yield=0.0,     # No dividends
    inflation_rate=0.02
)
```

### Tech Stock with Crashes
```python
# Jump diffusion with negative jumps (crashes)
simulator.jump_diffusion_model(
    n_simulations=1000,
    n_days=252,
    volatility=0.25,
    drift=0.12,
    jump_intensity=0.05,    # 5% chance of jump per year
    jump_mean=-0.1,         # Average jump is -10%
    jump_std=0.2,           # Jump volatility
    inflation_rate=0.02
)
```

### Bull/Bear Market Cycles
```python
# Regime switching between bull and bear markets
simulator.regime_switching_model(
    n_simulations=1000,
    n_days=252,
    volatility_low=0.15,    # Bull market volatility
    volatility_high=0.35,   # Bear market volatility
    drift_low=0.12,         # Bull market return
    drift_high=-0.05,       # Bear market return
    transition_prob=0.05,   # 5% chance of regime change per day
    inflation_rate=0.02
)
```

### High-Frequency Trading Simulation
```python
# Short-term simulation with high volatility
simulator.geometric_brownian_motion(
    n_simulations=5000,     # More simulations for better statistics
    n_days=5,               # 5 trading days
    volatility=0.4,         # High volatility
    drift=0.0,              # No drift
    dividend_yield=0.0,
    inflation_rate=0.0
)
```

### Long-Term Investment Simulation
```python
# 5-year simulation
simulator.geometric_brownian_motion(
    n_simulations=1000,
    n_days=1260,            # 5 years * 252 trading days
    volatility=0.2,
    drift=0.08,
    dividend_yield=0.02,
    inflation_rate=0.03
)
```

## Parameter Guidelines

### Volatility Ranges
- **Very Low**: 0.05-0.10 (Government bonds, utilities)
- **Low**: 0.10-0.20 (Blue-chip stocks)
- **Medium**: 0.20-0.30 (Mid-cap stocks)
- **High**: 0.30-0.50 (Small-cap stocks, growth stocks)
- **Very High**: 0.50+ (Penny stocks, cryptocurrencies)

### Drift Ranges
- **Negative**: -0.20 to 0.0 (Declining companies, bear markets)
- **Low**: 0.0 to 0.05 (Conservative investments)
- **Medium**: 0.05 to 0.10 (Market average)
- **High**: 0.10 to 0.20 (Growth stocks)
- **Very High**: 0.20+ (High-growth companies)

### Jump Parameters
- **jump_intensity**: 0.01-0.05 (rare events) to 0.1-0.5 (frequent events)
- **jump_mean**: -0.2 to 0.2 (negative for crashes, positive for rallies)
- **jump_std**: 0.1 to 0.5 (volatility of jump sizes)

### Regime Switching
- **transition_prob**: 0.01-0.05 (stable regimes) to 0.1-0.3 (volatile regimes)
- **volatility_low**: 0.10-0.20 (calm periods)
- **volatility_high**: 0.30-0.50 (stressful periods)

## Interactive Usage

You can also use the interactive simulator to set parameters step by step:

```bash
python interactive_simulator.py
```

This will guide you through setting each parameter with validation and helpful descriptions.

## Programmatic Usage

```python
from monte_carlo_simulator import MonteCarloStockSimulator

# Initialize simulator
simulator = MonteCarloStockSimulator(initial_price=100.0, risk_free_rate=0.03)

# Run simulation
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
```
