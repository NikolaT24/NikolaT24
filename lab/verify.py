"""Rebuild the profile's example and check the cutoffs, labels and widget endpoints."""

import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

import nbformat
from nbclient import NotebookClient

from animate import charts

ROOT = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, ROOT / "lab/test_badges.py"], check=True)

notebook = nbformat.read(ROOT / "lab/review-budget.ipynb", as_version=4)
nbformat.validate(notebook)

# Run the same cells as a visitor. Never commit a kernel's widget state.
checks = """
assert len(y) == 24000 and y.sum() == 3298
assert len(y_holdout) == 6000
assert round(roc_auc_score(y, scores), 3) == 0.892
assert example.values.tolist() == [
    [6309, 2686, 3623, 612, 2309],
    [3740, 2200, 1540, 1098, 0],
    [1440, 1193, 247, 2105, 0],
    [4000, 2263, 1737, 1035, 0],
]
for limit in [0, 1500, 4000, len(y)]:
    budget.value = limit
    assert review_top(limit).sum() == limit
    for threshold in [0.0, 0.5, 0.7, 0.9, 1.0]:
        cutoff.value = threshold
        results = compare([cutoff.value], budget.value)
        assert (results.Caught + results.Missed == y.sum()).all()
        assert (results.Caught + results["False alarms"] == results.Reviews).all()
        assert results.iloc[1]["Over budget"] == 0
"""
notebook.cells.append(nbformat.v4.new_code_cell(checks))
NotebookClient(notebook, timeout=120, kernel_name="python3").execute()

# Both résumé links point to the portfolio so a second PDF cannot drift.
profile = (ROOT / "README.md").read_text(encoding="utf-8")
for label, route in (("Résumé", "/resume/"), ("Lebenslauf", "/de/resume/")):
    assert profile.count(f"[{label}](https://nikolatopalov.com{route})") == 1

# Keep the demo and the explanation of its scores in the same project row.
mirror = "https://github.com/NikolaT24/AccentMirror"
rows = [line for line in profile.splitlines() if line.startswith(f"| [AccentMirror]({mirror})")]
assert len(rows) == 1
assert "(https://nikolatopalov.com/accentmirror/#studio)" in rows[0]
assert f"({mirror}#reading-the-percentages)" in rows[0]

for filename in ("paper-trail.svg", "review-budget.svg"):
    graphic = ElementTree.parse(ROOT / "assets" / filename)
    assert graphic.find("{*}desc").text
    assert profile.count("assets/" + filename) == 1

# Check the README against the exact names rendered by the publishing job.
output = "https://raw.githubusercontent.com/NikolaT24/NikolaT24/output/"
for filename in (*charts(), "github-contribution-grid-snake.svg", "github-contribution-grid-snake-dark.svg"):
    assert profile.count(output + filename) == 1, filename

print("Verified notebook, cutoffs, 20 slider combinations, diagrams, animations, résumé links and AccentMirror links.")
