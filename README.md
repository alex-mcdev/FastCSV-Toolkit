# Aurora CSV Voyage

Aurora CSV Voyage is a solo hobby CLI that helps analysts dialogue with CSV-like messes, scorer them quickly, and leave subtle breadcrumbs for the next exploratory pass.

## Motivation
I built this in spare evenings to mimic how I would approach a sketchy dataset before I jump into heavier tooling. I keep the workflow text-first, with just enough guidance to keep curiosity flowing.

## Highlights
- Sketches column summaries and flags surprising values without firing up a GUI.
- Keeps a tiny session log so each run can echo what it noticed.
- Ships with a sample configuration for quick tries and later automation.

## Where it goes next
- Add more column-typing helpers (dates, balances, geopoints).
- Experiment with light-weight chart exports (ASCII + markdown snippets).
- Layer in a tiny interactive mode.

## Getting started
1. Install any needed helpers (I keep it to the Python standard library so just use your normal interpreter).
2. Run `python3 -m src.aurora data/sample-observations.csv` or drop `data/sample-observations.csv` into the `bin/aurora` starter script.
3. Check `aurora-notes.log` beside the dataset for the tiny session breadcrumb log.

## Sample data
- `data/sample-observations.csv` contains a small mix of scores and review flags to exercise the oddball detector.

## Testing
- There is a simple `tests/test_aurora.py` that exercises the inference helpers with `pytest tests/test_aurora.py`.
