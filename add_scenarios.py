import nbformat

notebook_path = 'notebooks/custom_portfolio_optimization.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

# Create a new markdown cell
new_md = nbformat.v4.new_markdown_cell(source="# Testing Different Regimes and Scenarios\nHere we run the optimization across multiple regimes (time periods) and scenario generation methods (e.g., historical vs. Log-Normal GBM) to observe how the portfolio allocation shifts.")

# Create a new code cell
new_code = nbformat.v4.new_code_cell(source="""
results = []
regimes = {
    "full_period": (data.index.min().strftime('%Y-%m-%d'), data.index.max().strftime('%Y-%m-%d')),
    "2023_bull": ("2023-01-01", "2023-12-31"),
    "early_2024": ("2024-01-01", data.index.max().strftime('%Y-%m-%d'))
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
""")

nb.cells.extend([new_md, new_code])

with open(notebook_path, 'w', encoding='utf-8') as f:
    nbformat.write(nb, f)

print("Notebook updated successfully.")
