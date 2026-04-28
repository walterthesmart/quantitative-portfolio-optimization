import sys
import os
import yfinance as yf
import pandas as pd
import cvxpy as cp
import numpy as np

from cufolio.cvar_optimizer import CVaR
from cufolio.cvar_parameters import CvarParameters
from cufolio.utils import calculate_returns
from cufolio import cvar_utils

longs = ['IAU', 'GDX', 'COPX', 'XLE', 'XLB', 'XLU', 'XLI', 'XLP', 'EWZ', 'ECH', 'EZA', 'EDZ', 'BITI', 'EWW', 'INDA', 'VNM', 'EWS', 'EWL', 'DXJ', 'EWY', 'EWT', 'SQQQ']
shorts = ['YELP', 'ASAN', 'DOCU', 'CRM', 'PEGA', 'XHB', 'ARKW', 'MNDY', 'WDAY', 'TEAM', 'DDOG']
tickers = longs + shorts

# Download data
print("Downloading data...")
data = yf.download(tickers, start="2022-06-25", end="2024-04-01") # BITI was created around Jun 2022
data = data['Close']
# Fill missing data to avoid dropping the whole column if possible
data = data.ffill().bfill()
data = data.dropna(axis=1)

# Ensure our tickers are in the downloaded columns
valid_tickers = list(data.columns)
print("Valid tickers:", valid_tickers)

# Setup bounds
w_min_dict = {t: 0.0 for t in longs if t in valid_tickers}
w_min_dict.update({t: -1.0 for t in shorts if t in valid_tickers})

w_max_dict = {t: 1.0 for t in longs if t in valid_tickers}
w_max_dict.update({t: 0.0 for t in shorts if t in valid_tickers})

regime_dict = {"name": "recent", "range": (data.index.min().strftime('%Y-%m-%d'), data.index.max().strftime('%Y-%m-%d'))}
returns_compute_settings = {'return_type': 'LOG', 'freq': 1}

print("Calculating returns...")
returns_dict = calculate_returns(data, regime_dict, returns_compute_settings)

print("Generating scenarios...")
scenario_generation_settings = {'num_scen': 10000, 
                                'fit_type': 'no_fit', 
                                'verbose': False
                                }
returns_dict = cvar_utils.generate_cvar_data(returns_dict, scenario_generation_settings)

print("Setting up parameters...")
cvar_params = CvarParameters()
cvar_params.w_min = w_min_dict
cvar_params.w_max = w_max_dict
cvar_params.update_c_min(0.0)
cvar_params.update_c_max(1.0)
cvar_params.update_L_tar(2.0) # Allow up to 2.0 leverage

api_settings = {
    "api": "cvxpy",
    "weight_constraints_type": "parameter",
    "cash_constraints_type": "parameter"
}

optimizer = CVaR(returns_dict, cvar_params, api_settings=api_settings)

print("Solving optimization problem...")
result, portfolio = optimizer.solve_optimization_problem({"solver": cp.CLARABEL})

print("\n=== OPTIMIZATION RESULTS ===")
if result is not None:
    print(f"Objective: {result.get('obj', 'N/A')}")
    print(f"CVaR: {result.get('CVaR', 'N/A')}")
    print(f"Expected Return: {result.get('return', 'N/A')}")
    print("\nPortfolio Weights:")
    for k, v in zip(portfolio.tickers, portfolio.weights):
        if abs(v) > 1e-4:
            print(f"{k}: {v:.4f}")
    print(f"\nCash: {portfolio.cash:.4f}")
else:
    print("Optimization failed.")
