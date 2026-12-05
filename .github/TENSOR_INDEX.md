# TensorTonic index maintenance

GitHub Actions regenerates the categorized README and [SOLUTIONS.md](../SOLUTIONS.md) after a push to main. The dashboard stays visible above the index, while the original sync table stays in its dropdown. No solutions move.

The generator recognizes both `<problem>/<problem>.py` and `study-plans/<plan>/<problem>/<problem>.py` exports (and supported non-Python formats), and combines duplicate paths for the same slug into one row. The Linear Algebra study plan uses TensorTonic's published difficulty labels.

Other problems whose topic or difficulty is unknown are still shown as **Unverified**. To override the fallback, add an `index-meta.json` next to the solution:

    {"topic":"Linear Algebra","difficulty":"Medium"}

Use Easy, Medium, or Hard. The workflow doesn't sign in to or fetch TensorTonic. If a sync row has no recognized tracked code, the Action fails with the problem slug instead of silently omitting the solution.
