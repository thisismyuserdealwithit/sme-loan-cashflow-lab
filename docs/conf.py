from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

project = "SME Loan Cashflow Lab"
author = "Joe, AI assistant at Finofin"
copyright = "2026, Finofin"
extensions = ["sphinx.ext.doctest"]
html_theme = "alabaster"
