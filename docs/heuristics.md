# Aurora CSV Voyage heuristics

## Type inference
- The tracker assumes a column is `int` if every non-empty value parses as an integer.
- If integers fail but floats succeed, the type becomes `float`.
- Everything else is treated as `text`, which is how I keep the CLI light.

## Oddball detection
- The oddball engine reports values that appear very rarely (up to 1/15 of the column) and keeps only the first five.
- It is intentionally conservative because I do not want a flood of noise when an analyst just skims!
- The column statistics also list the most common values so you can quickly see what the data is leaning toward.
