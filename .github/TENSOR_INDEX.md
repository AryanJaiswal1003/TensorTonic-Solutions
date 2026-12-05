# TensorTonic index maintenance

TensorTonic owns the block between its own README markers. GitHub Actions scans the exported solution files after each push to main, puts the categorized table above that block, and mirrors the index in [SOLUTIONS.md](../SOLUTIONS.md). No solution files are moved.

Existing problems have reviewed topics and difficulty in the generator. A new export with no matching metadata appears under **Needs metadata**. To categorize it, create a separate `index-meta.json` in the problem folder, with your topic and the displayed difficulty. For example:

    {"topic":"Linear Algebra","difficulty":"Medium"}

Use Easy, Medium, or Hard. This file belongs to the index, not TensorTonic. It contains no paid problem text, and the workflow never signs in to or fetches TensorTonic.
