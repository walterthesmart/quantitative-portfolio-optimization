with open('notebooks/cvar_basic.ipynb', 'r', encoding='utf-8') as f:
    content = f.read()

new_content = content.replace(
    "'AMZN-JPM':({'AMZN': 0.72, 'JPM': 0.18}, 0.1)",
    "'IAU-GDX':({'IAU': 0.72, 'GDX': 0.18}, 0.1)"
).replace(
    "'AAPL-MSFT': ({'AAPL': 0.29, 'MSFT': 0.61}, 0.1)",
    "'COPX-XLE': ({'COPX': 0.29, 'XLE': 0.61}, 0.1)"
).replace(
    "'NKE-MCD': ({'MCD': 0.65, 'NKE': 0.25}, 0.1)",
    "'XLB-XLU': ({'XLB': 0.65, 'XLU': 0.25}, 0.1)"
)

with open('notebooks/cvar_basic.ipynb', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replaced text in notebook.")
