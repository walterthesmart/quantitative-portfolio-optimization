import nbformat
import re

notebook_path = 'notebooks/custom_portfolio_optimization.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

# 1. Update the data download range in cell 2
# We replace start="2022-06-25", end="2024-04-01" with start="2000-01-01", end="2026-04-01"
cell_2_source = nb.cells[2].source
cell_2_source = re.sub(r'start=".*?"', 'start="2000-01-01"', cell_2_source)
cell_2_source = re.sub(r'end=".*?"', 'end="2026-04-01"', cell_2_source)
nb.cells[2].source = cell_2_source

# 2. Update the regimes dictionary in the last cell
last_cell = nb.cells[-1]

new_source = """
results = []
regimes = {
    "pre_crisis": ("2005-01-01", "2007-10-01"),
    "crisis": ("2007-10-01", "2009-04-01"),
    "post_crisis": ("2009-06-30", "2014-06-30"),
    "oil_price_crash": ("2014-06-01", "2016-03-01"),
    "FAANG_surge": ("2015-01-01", "2021-01-01"),
    "covid": ("2020-01-01", "2023-01-01"),
    "recent": ("2022-01-01", "2024-07-01")
}

scenario_types = ["no_fit", "log_gbm"]

for regime_name, regime_range in regimes.items():
    regime_dict = {"name": regime_name, "range": regime_range}
    returns_compute_settings = {'return_type': 'LOG', 'freq': 1}
    
    print(f"\\n--- Processing Regime: {regime_name} {regime_range} ---")
    returns_dict = calculate_returns(data, regime_dict, returns_compute_settings)
    
    for fit_type in scenario_types:
        print(f"Generating scenarios with {fit_type}...")
        scenario_settings = {'num_scen': 10000, 'fit_type': fit_type, 'verbose': False}
        scen_returns_dict = cvar_utils.generate_cvar_data(returns_dict, scenario_settings)
        
        # Configure Optimization Parameters
        cvar_params = CvarParameters()
        cvar_params.w_min = w_min_dict
        cvar_params.w_max = w_max_dict
        cvar_params.update_c_min(0.0)
        cvar_params.update_c_max(1.0)
        cvar_params.update_L_tar(2.0)
        
        api_settings = {
            "api": "cvxpy",
            "weight_constraints_type": "parameter",
            "cash_constraints_type": "parameter"
        }
        
        optimizer = CVaR(scen_returns_dict, cvar_params, api_settings=api_settings)
        result, portfolio = optimizer.solve_optimization_problem({"solver": cp.CLARABEL})
        
        if result:
            print(f"[{regime_name} | {fit_type}] Expected Return: {result.get('return'):.4f}, CVaR: {result.get('CVaR'):.4f}")
            # print top 3 positions
            sorted_weights = sorted(zip(portfolio.tickers, portfolio.weights), key=lambda x: abs(x[1]), reverse=True)
            top_3 = ", ".join([f"{k}: {v:.3f}" for k, v in sorted_weights[:3]])
            print(f"Top 3 allocations: {top_3}")
"""
last_cell.source = new_source

with open(notebook_path, 'w', encoding='utf-8') as f:
    nbformat.write(nb, f)

print("Notebook updated successfully.")
