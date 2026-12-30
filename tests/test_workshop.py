"""Every notebook must run from start to finish, and every link must point to a real file."""
import re
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

ROOT = Path(__file__).parents[1]
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))


def printed(path):
    book = nbformat.read(path, 4)
    NotebookClient(book, timeout=120, kernel_name="python3").execute()
    return "".join(o.get("text", "") for c in book.cells if c.cell_type == "code" for o in c.outputs)


def test_there_are_four_notebooks():
    assert len(NOTEBOOKS) == 4


@pytest.mark.parametrize("path, expected", list(zip(NOTEBOOKS, [
    "are not in the training data", "the quote is not in the study", "6 of 10 found", "negative found: 0 of 4"])), ids=lambda x: getattr(x, "stem", ""))
def test_notebook_runs_and_makes_its_point(path, expected):
    assert expected in printed(path)


@pytest.mark.parametrize("path", sorted(ROOT.glob("*.md")), ids=lambda p: p.name)
def test_links_work(path):
    for link in re.findall(r"\]\((?!https?:)([^)#]+)", path.read_text(encoding="utf-8")):
        assert (path.parent / link).exists(), link
