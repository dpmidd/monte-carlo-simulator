# Available Scripts

This directory contains several Python scripts for running Monte Carlo stock price simulations. Here's what each script does:

## Main Scripts

### `monte_carlo_simulator.py`
The core simulation engine with the `MonteCarloStockSimulator` class. This script can be run directly to see example simulations.

**Usage:**
```bash
python monte_carlo_simulator.py
```

**Features:**
- Geometric Brownian Motion
- Jump Diffusion Model
- Regime Switching Model
- Statistical analysis
- Visualization
- CSV export

### `interactive_simulator.py`
An interactive command-line interface that guides you through setting up and running simulations with custom parameters.

**Usage:**
```bash
python interactive_simulator.py
```

**Features:**
- Step-by-step parameter input
- Input validation
- Multiple simulation types
- Visualization options
- Export options

### `example_usage.py`
Detailed examples showing how to use the simulator programmatically with different scenarios.

**Usage:**
```bash
python example_usage.py
```

**Features:**
- Conservative stock simulation
- Growth stock simulation
- Jump diffusion simulation
- Regime switching simulation
- Custom scenarios

## Demo and Testing Scripts

### `demo.py`
A quick demo that shows the key features and runs pre-defined scenarios.

**Usage:**
```bash
python demo.py
```

**Features:**
- Pre-defined scenarios
- Quick results overview
- Scenario comparison
- Optional visualizations

### `test_simulator.py`
Tests the installation and basic functionality of the simulator.

**Usage:**
```bash
python test_simulator.py
```

**Features:**
- Import testing
- Basic functionality testing
- Error reporting

### `setup.py`
Helps set up the environment and install required packages.

**Usage:**
```bash
python setup.py
```

**Features:**
- Python version checking
- Package installation
- Installation testing

## Getting Started

1. **Quick Start:**
   ```bash
   python setup.py          # Set up environment
   python demo.py           # See a quick demo
   ```

2. **Interactive Mode:**
   ```bash
   python interactive_simulator.py
   ```

3. **Programmatic Usage:**
   ```bash
   python example_usage.py
   ```

4. **Full Examples:**
   ```bash
   python monte_carlo_simulator.py
   ```

## File Structure

```
monte-carlo/
├── monte_carlo_simulator.py    # Core simulation engine
├── interactive_simulator.py    # Interactive interface
├── example_usage.py            # Usage examples
├── demo.py                     # Quick demo
├── test_simulator.py           # Testing script
├── setup.py                    # Setup script
├── requirements.txt            # Python dependencies
├── README.md                   # Documentation
└── SCRIPTS.md                  # This file
```

## Dependencies

All scripts require the packages listed in `requirements.txt`:
- numpy
- pandas
- matplotlib
- seaborn
- scipy

## Tips

- Start with `demo.py` to see what the simulator can do
- Use `interactive_simulator.py` for custom simulations
- Check `example_usage.py` for code examples
- Run `test_simulator.py` if you encounter issues
