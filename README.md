# Sportradar equity research

Institutional equity research, financial modelling, DCF, reverse DCF and quantitative analysis of Sportradar Group AG using Python.

**Work in progress — not a published investment recommendation.** Method B (operating obligations) is the provisional primary framework. Method A (debt-like rights) remains a methodological cross-check.

## Run locally

Python 3.11+, no third-party dependencies for the core engine.

```sh
python -m unittest discover -s tests -v
python -m src.run
```

The model takes dated public financial inputs and analyst-selected assumptions. Run output is JSON; generated files are ignored by Git. Cash flows are EUR millions; share values are USD. All assumptions are conditional, not management guidance.

## Publication gate

Before publication: reconcile rights cash flows and credit FOCF, rebuild contract-year economics, validate cash/share count and risk estimates, compare equivalent economic treatments, independently audit and produce the final report. No private spreadsheet URLs, source PDFs, personal information or licensed cover artwork are included in this public repository.
