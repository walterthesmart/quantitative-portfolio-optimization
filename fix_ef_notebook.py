"""Update efficient_frontier.ipynb cell 3 to use the entire portfolio."""
import json

with open('notebooks/efficient_frontier.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

code_cells = [(i, c) for i, c in enumerate(nb['cells']) if c['cell_type'] == 'code']

# --- Fix Cell 3 (EF settings - code idx 3) ---
nb_idx = code_cells[3][0]
cell = code_cells[3][1]
cell['source'] = [
    "# Efficient Frontier (EF) Settings\n",
    "\n",
    "# Define custom portfolio to display on the EF plot\n",
    "# Using ALL tickers from the custom portfolio dataset\n",
    "long_weights = {ticker: 0.04 for ticker in longs}   # 22 longs x 4% = 88%\n",
    "short_weights = {ticker: -0.02 for ticker in shorts}  # 11 shorts x -2% = -22%\n",
    "full_portfolio_weights = {**long_weights, **short_weights}\n",
    "full_portfolio_cash = 0.1  # 10% cash\n",
    "\n",
    "ef_custom_portfolios_dict = {\n",
    '    "Full Portfolio (Equal Weight)": (full_portfolio_weights, full_portfolio_cash)\n',
    "}\n",
    "\n",
    'ef_plot_title = f"Efficient Frontier Plot - {ef_dataset_name} ({ef_regime})"\n',
    'ef_output_folder = "../results/EF_results/" # Folder to save EF results\n',
    'ef_results_csv_path = os.path.join(ef_output_folder, "EF_results.csv")\n',
    'ef_plot_png_path = os.path.join(ef_output_folder, "EF_plot.png")\n',
    "\n",
    "# Range for risk aversion parameter (lambda_risk)\n",
    "ef_min_risk_aversion_exp = -3         # Corresponds to 1e-3 (high risk appetite)\n",
    "ef_max_risk_aversion_exp = 1          # Corresponds to 1e1 = 10 (risk-averse)\n",
    "ef_risk_aversion_steps = 30           # Number of risk aversion levels for a smoother EF\n",
    "\n",
    "# Prepare output directory\n",
    "os.makedirs(ef_output_folder, exist_ok=True)",
]
cell['outputs'] = []
cell['execution_count'] = None
print(f"Fixed cell 3 (nb index {nb_idx}): custom portfolio now includes ALL tickers")

with open('notebooks/efficient_frontier.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Notebook saved successfully!")
