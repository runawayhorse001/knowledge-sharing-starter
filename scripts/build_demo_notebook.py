
import json
import nbformat

with open("demo/demo_spec.json") as f:
    spec = json.load(f)

nb = nbformat.v4.new_notebook()
cells = []

for section in spec["sections"]:
    cells.append(nbformat.v4.new_markdown_cell(section["title"]))
    cells.append(nbformat.v4.new_code_cell(section["code"]))

nb["cells"] = cells

with open("demo/demo.ipynb", "w") as f:
    nbformat.write(nb, f)
