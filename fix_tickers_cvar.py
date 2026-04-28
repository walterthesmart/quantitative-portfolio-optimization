import nbformat

notebook_path = 'notebooks/cvar_basic.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

updated = False
for i, cell in enumerate(nb.cells):
    if cell.cell_type == 'code' and 'portfolios_dict =' in cell.source and 'AMZN' in cell.source:
        # Replace the old dictionary with a new one using valid tickers
        new_source = cell.source.replace(
            "'AMZN-JPM': ({'AMZN': 0.72, 'JPM': 0.18}, 0.1)",
            "'NVDA-VRT': ({'NVDA': 0.72, 'VRT': 0.18}, 0.1)"
        ).replace(
            "'AAPL-MSFT': ({'AAPL': 0.29, 'MSFT': 0.61}, 0.1)",
            "'AMD-TSMC': ({'AMD': 0.29, 'TSM': 0.61}, 0.1)"
        ).replace(
            "'NKE-MCD': ({'MCD': 0.65, 'NKE': 0.25}, 0.1)",
            "'ASML-AVGO': ({'ASML': 0.65, 'AVGO': 0.25}, 0.1)"
        )
        cell.source = new_source
        updated = True
        print(f"Updated portfolios_dict in cell {i}")

if updated:
    with open(notebook_path, 'w', encoding='utf-8') as f:
        nbformat.write(nb, f)
    print("Notebook updated successfully.")
else:
    print("Cell not found.")
