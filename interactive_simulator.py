#!/usr/bin/env python3
"""
Interactive Monte Carlo Stock Price Simulator

This script provides an interactive interface for running Monte Carlo simulations
with user-defined parameters.
"""

from monte_carlo_simulator import MonteCarloStockSimulator
import sys

def get_float_input(prompt, default=None, min_val=None, max_val=None):
    """Get a float input from user with validation."""
    while True:
        try:
            if default is not None:
                user_input = input(f"{prompt} (default: {default}): ").strip()
                if not user_input:
                    return default
            else:
                user_input = input(f"{prompt}: ").strip()
            
            value = float(user_input)
            
            if min_val is not None and value < min_val:
                print(f"Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"Value must be at most {max_val}")
                continue
                
            return value
        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)

def get_int_input(prompt, default=None, min_val=None, max_val=None):
    """Get an integer input from user with validation."""
    while True:
        try:
            if default is not None:
                user_input = input(f"{prompt} (default: {default}): ").strip()
                if not user_input:
                    return default
            else:
                user_input = input(f"{prompt}: ").strip()
            
            value = int(user_input)
            
            if min_val is not None and value < min_val:
                print(f"Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"Value must be at most {max_val}")
                continue
                
            return value
        except ValueError:
            print("Please enter a valid integer")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)

def get_choice(prompt, choices):
    """Get a choice from a list of options."""
    while True:
        print(f"\n{prompt}")
        for i, choice in enumerate(choices, 1):
            print(f"{i}. {choice}")
        
        try:
            choice_num = int(input("Enter your choice: ")) - 1
            if 0 <= choice_num < len(choices):
                return choices[choice_num]
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)

def run_geometric_brownian_motion(simulator):
    """Run a Geometric Brownian Motion simulation."""
    print("\n" + "="*50)
    print("Geometric Brownian Motion Simulation")
    print("="*50)
    
    # Get parameters
    n_simulations = get_int_input("Number of simulations", default=1000, min_val=100, max_val=10000)
    n_days = get_int_input("Number of trading days", default=252, min_val=1, max_val=1000)
    initial_price = get_float_input("Initial stock price", default=100.0, min_val=0.01)
    volatility = get_float_input("Annual volatility (0.0-1.0)", default=0.2, min_val=0.0, max_val=1.0)
    drift = get_float_input("Expected annual return", default=0.08, min_val=-1.0, max_val=1.0)
    dividend_yield = get_float_input("Annual dividend yield", default=0.02, min_val=0.0, max_val=0.5)
    inflation_rate = get_float_input("Annual inflation rate", default=0.03, min_val=0.0, max_val=0.5)
    
    # Update simulator
    simulator.initial_price = initial_price
    
    # Run simulation
    print(f"\nRunning {n_simulations} simulations over {n_days} days...")
    results = simulator.geometric_brownian_motion(
        n_simulations=n_simulations,
        n_days=n_days,
        volatility=volatility,
        drift=drift,
        dividend_yield=dividend_yield,
        inflation_rate=inflation_rate
    )
    
    # Analyze results
    analysis = simulator.analyze_results('gbm')
    
    # Display results
    print("\n" + "="*50)
    print("SIMULATION RESULTS")
    print("="*50)
    print(f"Initial Price: ${initial_price:.2f}")
    print(f"Mean Final Price: ${analysis['mean_final_price']:.2f}")
    print(f"Median Final Price: ${analysis['median_final_price']:.2f}")
    print(f"Standard Deviation: ${analysis['std_final_price']:.2f}")
    print(f"Minimum Price: ${analysis['min_final_price']:.2f}")
    print(f"Maximum Price: ${analysis['max_final_price']:.2f}")
    print(f"Expected Return: {analysis['total_return_mean']:.1%}")
    print(f"Return Volatility: {analysis['total_return_std']:.1%}")
    print(f"Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${analysis['var_95']:.2f}")
    print(f"Conditional VaR (95%): ${analysis['cvar_95']:.2f}")
    
    return results, analysis

def run_jump_diffusion(simulator):
    """Run a Jump Diffusion simulation."""
    print("\n" + "="*50)
    print("Jump Diffusion Simulation")
    print("="*50)
    
    # Get parameters
    n_simulations = get_int_input("Number of simulations", default=1000, min_val=100, max_val=10000)
    n_days = get_int_input("Number of trading days", default=252, min_val=1, max_val=1000)
    initial_price = get_float_input("Initial stock price", default=100.0, min_val=0.01)
    volatility = get_float_input("Annual volatility (0.0-1.0)", default=0.2, min_val=0.0, max_val=1.0)
    drift = get_float_input("Expected annual return", default=0.08, min_val=-1.0, max_val=1.0)
    jump_intensity = get_float_input("Jump intensity (jumps per year)", default=0.1, min_val=0.0, max_val=10.0)
    jump_mean = get_float_input("Mean jump size", default=0.0, min_val=-1.0, max_val=1.0)
    jump_std = get_float_input("Jump volatility", default=0.3, min_val=0.0, max_val=1.0)
    inflation_rate = get_float_input("Annual inflation rate", default=0.03, min_val=0.0, max_val=0.5)
    
    # Update simulator
    simulator.initial_price = initial_price
    
    # Run simulation
    print(f"\nRunning {n_simulations} simulations over {n_days} days...")
    results = simulator.jump_diffusion_model(
        n_simulations=n_simulations,
        n_days=n_days,
        volatility=volatility,
        drift=drift,
        jump_intensity=jump_intensity,
        jump_mean=jump_mean,
        jump_std=jump_std,
        inflation_rate=inflation_rate
    )
    
    # Analyze results
    analysis = simulator.analyze_results('jump_diffusion')
    
    # Display results
    print("\n" + "="*50)
    print("SIMULATION RESULTS")
    print("="*50)
    print(f"Initial Price: ${initial_price:.2f}")
    print(f"Mean Final Price: ${analysis['mean_final_price']:.2f}")
    print(f"Median Final Price: ${analysis['median_final_price']:.2f}")
    print(f"Standard Deviation: ${analysis['std_final_price']:.2f}")
    print(f"Minimum Price: ${analysis['min_final_price']:.2f}")
    print(f"Maximum Price: ${analysis['max_final_price']:.2f}")
    print(f"Expected Return: {analysis['total_return_mean']:.1%}")
    print(f"Return Volatility: {analysis['total_return_std']:.1%}")
    print(f"Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${analysis['var_95']:.2f}")
    print(f"Conditional VaR (95%): ${analysis['cvar_95']:.2f}")
    
    return results, analysis

def run_regime_switching(simulator):
    """Run a Regime Switching simulation."""
    print("\n" + "="*50)
    print("Regime Switching Simulation")
    print("="*50)
    
    # Get parameters
    n_simulations = get_int_input("Number of simulations", default=1000, min_val=100, max_val=10000)
    n_days = get_int_input("Number of trading days", default=252, min_val=1, max_val=1000)
    initial_price = get_float_input("Initial stock price", default=100.0, min_val=0.01)
    volatility_low = get_float_input("Low volatility regime (0.0-1.0)", default=0.15, min_val=0.0, max_val=1.0)
    volatility_high = get_float_input("High volatility regime (0.0-1.0)", default=0.35, min_val=0.0, max_val=1.0)
    drift_low = get_float_input("Low volatility regime return", default=0.12, min_val=-1.0, max_val=1.0)
    drift_high = get_float_input("High volatility regime return", default=-0.05, min_val=-1.0, max_val=1.0)
    transition_prob = get_float_input("Transition probability per day", default=0.05, min_val=0.0, max_val=1.0)
    inflation_rate = get_float_input("Annual inflation rate", default=0.03, min_val=0.0, max_val=0.5)
    
    # Update simulator
    simulator.initial_price = initial_price
    
    # Run simulation
    print(f"\nRunning {n_simulations} simulations over {n_days} days...")
    results = simulator.regime_switching_model(
        n_simulations=n_simulations,
        n_days=n_days,
        volatility_low=volatility_low,
        volatility_high=volatility_high,
        drift_low=drift_low,
        drift_high=drift_high,
        transition_prob=transition_prob,
        inflation_rate=inflation_rate
    )
    
    # Analyze results
    analysis = simulator.analyze_results('regime_switching')
    
    # Display results
    print("\n" + "="*50)
    print("SIMULATION RESULTS")
    print("="*50)
    print(f"Initial Price: ${initial_price:.2f}")
    print(f"Mean Final Price: ${analysis['mean_final_price']:.2f}")
    print(f"Median Final Price: ${analysis['median_final_price']:.2f}")
    print(f"Standard Deviation: ${analysis['std_final_price']:.2f}")
    print(f"Minimum Price: ${analysis['min_final_price']:.2f}")
    print(f"Maximum Price: ${analysis['max_final_price']:.2f}")
    print(f"Expected Return: {analysis['total_return_mean']:.1%}")
    print(f"Return Volatility: {analysis['total_return_std']:.1%}")
    print(f"Sharpe Ratio: {analysis['sharpe_ratio']:.2f}")
    print(f"Value at Risk (95%): ${analysis['var_95']:.2f}")
    print(f"Conditional VaR (95%): ${analysis['cvar_95']:.2f}")
    
    return results, analysis

def main():
    """Main interactive loop."""
    print("Monte Carlo Stock Price Simulator - Interactive Mode")
    print("=" * 55)
    print("This tool allows you to run Monte Carlo simulations with custom parameters.")
    print("Press Ctrl+C at any time to exit.")
    
    # Initialize simulator
    simulator = MonteCarloStockSimulator()
    
    while True:
        try:
            # Get simulation type
            simulation_type = get_choice(
                "Choose a simulation type:",
                ["Geometric Brownian Motion", "Jump Diffusion", "Regime Switching", "Exit"]
            )
            
            if simulation_type == "Exit":
                print("Goodbye!")
                break
            
            # Run the selected simulation
            if simulation_type == "Geometric Brownian Motion":
                results, analysis = run_geometric_brownian_motion(simulator)
            elif simulation_type == "Jump Diffusion":
                results, analysis = run_jump_diffusion(simulator)
            elif simulation_type == "Regime Switching":
                results, analysis = run_regime_switching(simulator)
            
            # Ask about visualization
            show_plots = get_choice(
                "Would you like to see visualizations?",
                ["Yes", "No"]
            )
            
            if show_plots == "Yes":
                print("\nGenerating visualizations...")
                if simulation_type == "Geometric Brownian Motion":
                    simulator.plot_simulation_paths('gbm')
                    simulator.plot_distribution('gbm')
                elif simulation_type == "Jump Diffusion":
                    simulator.plot_simulation_paths('jump_diffusion')
                    simulator.plot_distribution('jump_diffusion')
                elif simulation_type == "Regime Switching":
                    simulator.plot_simulation_paths('regime_switching')
                    simulator.plot_distribution('regime_switching')
            
            # Ask about export
            export_data = get_choice(
                "Would you like to export the results to CSV?",
                ["Yes", "No"]
            )
            
            if export_data == "Yes":
                filename = input("Enter filename (default: simulation_results.csv): ").strip()
                if not filename:
                    filename = "simulation_results.csv"
                
                if simulation_type == "Geometric Brownian Motion":
                    simulator.export_results('gbm', filename)
                elif simulation_type == "Jump Diffusion":
                    simulator.export_results('jump_diffusion', filename)
                elif simulation_type == "Regime Switching":
                    simulator.export_results('regime_switching', filename)
            
            # Ask if user wants to run another simulation
            another = get_choice(
                "Would you like to run another simulation?",
                ["Yes", "No"]
            )
            
            if another == "No":
                print("Goodbye!")
                break
                
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()
