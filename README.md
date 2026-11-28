<div align="center">

<img src="assets/flow.svg" alt="csvpivot workflow" width="100%">

# CSVPivot

**Summarize large flat exports by the dimensions that matter, without opening a spreadsheet.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![MIT](https://img.shields.io/badge/license-MIT-8B5CF6)

</div>

Raw CSV exports are useful but hard to summarize repeatedly. CSVPivot groups rows by one or more columns and calculates count, sum, average, minimum or maximum for a selected numeric field.

## Features

- Group by multiple CSV columns.
- Calculate count, sum, average, minimum and maximum.
- Write a portable result CSV with stable ordering.
- Validate column names and numeric input instead of silently skipping bad rows.

## Quick start

Python 3.10 or newer. No third-party packages are required.

```bash
python3 main.py sales.csv --group region,product --value revenue --agg sum --output totals.csv
python3 main.py sales.csv --group region --agg count --output counts.csv
```

Run python3 main.py --help for the full command reference.

## Verify

```bash
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

Tests use temporary files and synthetic input.

## Data and privacy

All processing happens locally. There are no network calls, telemetry or API keys.

## Project layout

- main.py — application and built-in self-test.
- tests/test_main.py — automated core checks.
- assets/flow.svg — animated workflow mark.
- LICENSE — MIT.

## Contributing

Include a small reproducible input with bug reports. Keep pull requests focused and run the test suite before submitting.

## License

MIT. See [LICENSE](LICENSE).
