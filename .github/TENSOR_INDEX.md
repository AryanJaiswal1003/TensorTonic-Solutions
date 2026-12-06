# TensorTonic index maintenance

GitHub Actions builds the categorized README and [SOLUTIONS.md](../SOLUTIONS.md) after pushes to main. It keeps the dashboard above the index and leaves the native export table in its dropdown. Existing solution files are not moved.

Both root-level and study-plan solution folders are recognized. The index uses an explicit `index-meta.json` override when present, then previously verified labels and curated entries. For a new TensorTonic export it checks the topic and difficulty badges on the public problem page, with a public study-plan listing as a fallback for study-plan exports. Only labels are used, never problem text, paid content, or a login. Verified labels are saved in a hidden comment in SOLUTIONS.md so a temporary site failure won't undo them.

Rows are sorted Easy → Medium → Hard within each topic. Problems whose labels cannot be verified are kept visible rather than guessed. They can be resolved on a later run or overridden by adding an `index-meta.json` beside the solution:

    {"topic":"Linear Algebra","difficulty":"Medium"}

Use Easy, Medium, or Hard. A native sync row with no recognized tracked code fails the Action with the missing problem slug instead of silently dropping it.
