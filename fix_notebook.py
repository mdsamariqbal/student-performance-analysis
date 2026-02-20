import json

# Read data.py
with open('data.py', 'r') as f:
    data_content = f.read()

# Define split markers based on data.py structure
splits = [
    # 0: Imports & Dataset Creation
    (0, data_content.find('# -----------------------------\n# Make data messy')),
    # 1: Make data messy
    (data_content.find('# -----------------------------\n# Make data messy'), data_content.find('# -----------------------------\n# Handle Missing Values')),
    # 2: Handle Missing Values
    (data_content.find('# -----------------------------\n# Handle Missing Values'), data_content.find('# -----------------------------\n# Clean Categorical Data')),
    # 3: Feature Engineering
    (data_content.find('# -----------------------------\n# Clean Categorical Data'), data_content.find('# -----------------------------\n# Save Clean Data')),
    # 4: EDA
    (data_content.find('# -----------------------------\n# Save Clean Data'), len(data_content))
]

# Create code cells
def create_code_cell(source):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + '\n' for line in source.strip().split('\n')]
    }

# Read notebook
with open('student_analysis.ipynb', 'r') as f:
    notebook = json.load(f)

# The new cells array
new_cells = []

# Insert original cells and corresponding code
# Cell 0: Objective
# Cell 1: Dataset Creation
# Cell 2: Real-World Data Issues
# Cell 3: Data Cleaning
# Cell 4: Feature Engineering
# Cell 5: EDA
# Cell 6: Key Insights
# Cell 7: Conclusion

cells = notebook['cells']

# Objective
new_cells.append(cells[0])

# Dataset creation
new_cells.append(cells[1])
new_cells.append(create_code_cell(data_content[splits[0][0]:splits[0][1]]))

# Data Issues
new_cells.append(cells[2])
new_cells.append(create_code_cell(data_content[splits[1][0]:splits[1][1]]))

# Data cleaning
new_cells.append(cells[3])
new_cells.append(create_code_cell(data_content[splits[2][0]:splits[2][1]]))

# Feature Engineering
new_cells.append(cells[4])
new_cells.append(create_code_cell(data_content[splits[3][0]:splits[3][1]]))

# EDA
new_cells.append(cells[5])
new_cells.append(create_code_cell(data_content[splits[4][0]:splits[4][1]]))

# Key insights & Conclusion
new_cells.append(cells[6])
new_cells.append(cells[7])

notebook['cells'] = new_cells

with open('student_analysis.ipynb', 'w') as f:
    json.dump(notebook, f, indent=1)

print("Notebook updated.")
