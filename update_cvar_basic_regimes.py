import nbformat

notebook_path = 'notebooks/cvar_basic.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

updated = False
for i, cell in enumerate(nb.cells):
    if cell.cell_type == 'code' and 'regime_comparison_selected_dict' in cell.source:
        # Replace the commented lines with uncommented ones
        cell.source = cell.source.replace('# "post_crisis"', '"post_crisis"')
        cell.source = cell.source.replace('# "oil_price_crash"', '"oil_price_crash"')
        cell.source = cell.source.replace('# "FAANG_surge"', '"FAANG_surge"')
        cell.source = cell.source.replace('# "covid"', '"covid"')
        cell.source = cell.source.replace('# "recent"', '"recent"')
        updated = True
        print(f"Updated regimes in cell {i}")

if updated:
    with open(notebook_path, 'w', encoding='utf-8') as f:
        nbformat.write(nb, f)
    print("Notebook cvar_basic.ipynb updated successfully.")
else:
    print("Could not find the target cell.")
