import nbformat

notebook_path = 'notebooks/cvar_basic.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

updated = False
for i, cell in enumerate(nb.cells):
    if cell.cell_type == 'code' and 'portfolios_dict =' in cell.source and 'NVDA' in cell.source:
        new_source = cell.source.replace(
            "'NVDA-VRT': ({'NVDA': 0.72, 'VRT': 0.18}, 0.1)",
            "'IAU-GDX': ({'IAU': 0.72, 'GDX': 0.18}, 0.1)"
        ).replace(
            "'AMD-TSMC': ({'AMD': 0.29, 'TSM': 0.61}, 0.1)",
            "'COPX-XLE': ({'COPX': 0.29, 'XLE': 0.61}, 0.1)"
        ).replace(
            "'ASML-AVGO': ({'ASML': 0.65, 'AVGO': 0.25}, 0.1)",
            "'XLB-XLU': ({'XLB': 0.65, 'XLU': 0.25}, 0.1)"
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
