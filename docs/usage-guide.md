# Usage guide

## Running the CLI
1. Drop a CSV into the repository (try `data/sample-observations.csv`).
2. Run `python3 -m src.aurora data/sample-observations.csv` or `bin/aurora data/sample-observations.csv`.
3. The CLI prints type hints, missing counts, common values, and a tiny histogram before logging the session into `aurora-notes.log`.

## Testing
- Run `pytest tests/test_aurora.py` to keep the helper assertions honest.

## Next tweaks
- Replace the simple histogram with sparkline CSV exports if needed.
- Maybe add configuration to tweak the oddball threshold after the hobby sprint.
