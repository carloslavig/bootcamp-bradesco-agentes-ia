import json, re, sys
src = open("notebook.py", encoding="utf-8").read()
cells = []
for bloco in re.split(r"(?m)^# %%", src)[1:]:
    md = bloco.startswith(" [markdown]")
    corpo = bloco.split("\n", 1)[1].strip("\n")
    if md:
        corpo = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in corpo.split("\n"))
        cells.append({"cell_type": "markdown", "metadata": {}, "source": corpo.splitlines(True)})
    else:
        cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": corpo.splitlines(True)})
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open("deteccao_anomalias.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(cells), "celulas")
