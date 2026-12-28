"""Lets every lesson folder have its own solution.py: each test imports the one beside it."""

import sys


def pytest_pycollect_makemodule(module_path, parent):
    folder = str(module_path.parent)
    for sibling in module_path.parent.glob("*.py"):
        sys.modules.pop(sibling.stem, None)
    if folder in sys.path:
        sys.path.remove(folder)
    sys.path.insert(0, folder)
