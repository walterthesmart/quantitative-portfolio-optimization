import nbformat as nbf

nb = nbf.v4.new_notebook()

nb.cells.append(nbf.v4.new_markdown_cell("# Custom Portfolio Optimization\nThis notebook optimizes the custom portfolio based on the provided categories and tickers. To ensure we select more than 10 assets, we have tightened the maximum individual asset weight bounds (e.g., maximum 15% long or short per asset), forcing the optimizer to diversify."))

code = """
import sys
import os
import yfinance as yf
import pandas as pd
import cvxpy as cp
import numpy as np

# Adjust path to import cufolio
sys.path.append(os.path.join(os.getcwd(), '..', 'src'))
from cufolio.cvar_optimizer import CVaR
from cufolio.cvar_parameters import CvarParameters
from cufolio.utils import calculate_returns
from cufolio import cvar_utils
"""
nb.cells.append(nbf.v4.new_code_cell(code))

code2 = """
# Define our universe of assets based on the portfolio
longs = ['IAU', 'GDX', 'COPX', 'HOOD', 'AMZN', 'GOOGL', 'XLB', 'XLU', 'XLI', 'XLP', 'EFV', 'EEM', 'BITI', 'EWW', 'EZA', 'EWZ', 'EWS', 'UAE', 'DXJ', 'EWY', 'EWT']
shorts = ['YELP', 'ASAN', 'DOCU', 'CRM', 'PEGA', 'XHB', 'ARKW', 'MNDY', 'WDAY', 'TEAM', 'DDOG']
tickers = longs + shorts

# Download data
print("Downloading data...")
data = yf.download(tickers, start="2022-06-25", end="2024-04-01")
data = data['Close']

# Fill missing data
data = data.ffill().bfill()
data = data.dropna(axis=1)
valid_tickers = list(data.columns)
print(f"Valid tickers downloaded: {len(valid_tickers)}")
"""
nb.cells.append(nbf.v4.new_code_cell(code2))

code3 = """
# Set the maximum exposure to any single asset to 15% to force diversification
# By default, Mean-CVaR optimization creates highly concentrated portfolios
MAX_LONG_WEIGHT = 0.15
MAX_SHORT_WEIGHT = -0.15

w_min_dict = {t: 0.0 for t in longs if t in valid_tickers}
w_min_dict.update({t: MAX_SHORT_WEIGHT for t in shorts if t in valid_tickers})

w_max_dict = {t: MAX_LONG_WEIGHT for t in longs if t in valid_tickers}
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
"""
nb.cells.append(nbf.v4.new_code_cell(code3))

code4 = """
# Configure Optimization Parameters
cvar_params = CvarParameters()
cvar_params.w_min = w_min_dict
cvar_params.w_max = w_max_dict
cvar_params.update_c_min(0.0)
cvar_params.update_c_max(1.0)
cvar_params.update_L_tar(2.0) # Leverage target

api_settings = {
    "api": "cvxpy",
    "weight_constraints_type": "parameter",
    "cash_constraints_type": "parameter"
}

optimizer = CVaR(returns_dict, cvar_params, api_settings=api_settings)

print("Solving optimization problem...")
result, portfolio = optimizer.solve_optimization_problem({"solver": cp.CLARABEL})
"""
nb.cells.append(nbf.v4.new_code_cell(code4))

with open('notebooks/custom_portfolio_optimization.ipynb', 'w') as f:
    nbf.write(nb, f)
