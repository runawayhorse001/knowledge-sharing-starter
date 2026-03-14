
import os

for file in os.listdir("diagrams"):
    if file.endswith(".mmd"):
        name = file.replace(".mmd", "")
        os.system(f"mmdc -i diagrams/{file} -o diagrams/{name}.png")
