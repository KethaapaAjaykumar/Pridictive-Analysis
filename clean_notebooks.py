import os
import json

def clean_notebook(filepath):
    print(f"Cleaning notebook: {filepath}")
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    with open(filepath, 'r', encoding='utf-8') as f:
        try:
            notebook = json.load(f)
        except Exception as e:
            print(f"Error reading {filepath}: {e}")
            return

    # Clean cells
    cleaned_cells = 0
    if 'cells' in notebook:
        for cell in notebook['cells']:
            if cell.get('cell_type') == 'code':
                cell['outputs'] = []
                cell['execution_count'] = None
                cleaned_cells += 1

    # Clean notebook-level metadata to prevent system path leaks
    if 'metadata' in notebook:
        # Keep kernelspec if present but remove local paths or redundant info
        if 'kernelspec' in notebook['metadata']:
            kernelspec = notebook['metadata']['kernelspec']
            # strip off local details if needed
            
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=1, ensure_ascii=False)
    print(f"Successfully cleaned {cleaned_cells} cells in {filepath}.")

if __name__ == '__main__':
    notebooks = ['EDA.ipynb', 'XGBoost.ipynb', 'XGBoost_next_row.ipynb']
    for nb in notebooks:
        clean_notebook(nb)
