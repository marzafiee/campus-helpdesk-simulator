# Campus Helpdesk Simulator

An in-memory Python CLI for registering, processing, undoing and reporting campus helpdesk requests.

## Run

Run these commands in PowerShell from the repository root:

```powershell
python cli.py
python tests.py > test_results.txt
python experiment.py > experiment_results.txt
```

When starting the CLI, answer the `Load the sample requests? (y/n)` prompt to load the supplied examples.

## Files

- `models.py` - defines the request record and its status.
- `structures.py` - implements the linked waiting line, processing stack and category tree.
- `sorting.py` - implements insertion and merge ordering with a shared comparison counter.
- `helpdesk.py` - coordinates validation, registration, processing, undo, lookup and reports.
- `cli.py` - presents the interactive menu and calls the helpdesk.
- `tests.py` - runs the eight behavior and invariant checks.
- `experiment.py` - measures comparison counts for both ordering methods.
- `sample_requests.py` - supplies the `DEMO_REQUESTS` input records.
- `test_results.txt` - stores captured test output.
- `experiment_results.txt` - stores the comparison-count table.
- `README.md` - explains how to run and understand the project.

## Main classes and functions

- `Request` - stores request details and controlled status changes.
- `Node` - links one request to the next waiting-line node.
- `LinkedWaitingLine` - adds at either end and removes from the front in O(1) worst case.
- `ProcessingStack` - stores processed requests; push and pop are O(1) amortized.
- `CategoryNode` - stores a category label and child categories.
- `CategoryTree` - builds, displays and validates the fixed category hierarchy; find and validation are O(k).
- `Helpdesk` - coordinates the full request lifecycle; `find_by_id` is O(n).
- `sorting.py` functions - `reset_comparisons`, `get_comparisons`, `comes_before`, `insertion_sort`, `merge_sort` and `_merge`; insertion ordering is O(n²) worst and O(n) best, while merge ordering is O(n log n).

## Experiment

The experiment uses seed 222 with n = 50, 100, 200 and 400, each in ascending, descending and shuffled order. One comparison is one call to `comes_before()`.

## Acknowledgements

Sample data comes from `DEMO_REQUESTS` in the supplied `sample_requests.py`.

AI use: Notion AI coached me throughout the code and generated an html project tracker to make sure I was on track and drafted the report; pair.sh provided the build blueprint and hint-only reviews, and wrote this README and the file summary docstrings.
