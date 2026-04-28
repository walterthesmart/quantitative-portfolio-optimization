import nbformat
import re

notebook_path = 'notebooks/cvar_basic.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

# Find the cell that defines milp_cvar_params and has cp.CLARABEL
for i, cell in enumerate(nb.cells):
    if cell.cell_type == 'code' and 'milp_cvar_params' in cell.source and 'cp.CLARABEL' in cell.source:
        nb.cells[i].source = nb.cells[i].source.replace('cp.CLARABEL', 'cp.SCIPY')
        print(f"Updated cell {i}")

with open(notebook_path, 'w', encoding='utf-8') as f:
    nbformat.write(nb, f)

print("Notebook updated successfully.")
