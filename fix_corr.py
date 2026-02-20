import json

with open("student_analysis.ipynb", "r") as f:
    nb = json.load(f)

for cell in nb.get("cells", []):
    if cell["cell_type"] == "code":
        for i, line in enumerate(cell["source"]):
            if "df.corr()" in line:
                cell["source"][i] = line.replace("df.corr()", "df.corr(numeric_only=True)")

with open("student_analysis.ipynb", "w") as f:
    json.dump(nb, f, indent=1)

print("Correlation line updated.")
