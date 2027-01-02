# Sportradar | Equity Research

**NASDAQ: SRAD · Initiation of coverage · Model vintage 28 December 2026**

Independent student research | Heet Chaudhary

| Frozen valuation | Result |
|---|---:|
| Recommendation | SELL (moderate conviction) |
| Reference price (24 Dec 2026) | $13.67 |
| End-2026 intrinsic value | $9.07 |
| Indicative 12-month target | $10.00 |
| Return to reference | −26.8% |
| EUR WACC / terminal growth | 10.313% / 2.50% |
| Terminal ROIIC | 12.0% |

The thesis is a valuation argument, not a rejection of Sportradar's business quality. A rights-intensive competitive moat, economic stock-compensation costs, and demanding terminal cash-flow expectations constrain the value supported by our five-year FCFF model.

## Deliverables

- [Full 11-page research report (PDF)](reports/Sportradar_Research_Report.pdf) — business and industry, thesis, financial analysis, DCF, comparables, catalysts, risks, assumptions, and source register.
- [Interactive dashboard (HTML)](dashboard.html) — download the raw file and open it in a browser; no dependencies or network feeds. Includes WACC, growth and ROIIC controls, reverse DCF, sensitivity matrix, forecast export and charts. GitHub's file viewer displays the source; GitHub Pages hosting is not required to use it.
- [Python model](valuation.py) — reproduces the final operating forecast, economic FCFF, capital-cost assumptions, DCF, equity bridge, reverse DCF and peer valuation.
- [Investment conclusion and controls](research/2026-12-28_investment_conclusion.md)

## Reproduce

Python 3.11+; standard library only.

```sh
python valuation.py
```

The script prints a JSON model result and runs 26 arithmetic checks and input guards. All 26 passed in the local reproduction. The dashboard was checked in Chromium at the base case and at sensitivity endpoints. This is a reconciliation to the frozen valuation workbook, not an independent financial audit.

## Modeling conventions

- EUR millions, except share prices in USD; FX 1.0677 USD/EUR.
- FY2023–25 reported inputs, FY2026E from nine-month actuals and Q4 estimate, FY2027–31 explicit forecast.
- Rights and lease obligations are operating costs in Option B: cash principal and interest are reflected in economic FCFF; the related liabilities are not deducted again from EV.
- Terminal FCFF is calculated from normalized 2032 NOPAT and required reinvestment, not by mechanically growing temporary 2031 FCFF.
- $10.00 is a mechanical cost-of-equity roll-forward with fixed FX, claims and no distributions, not a guaranteed market price.
- Peers Genius Sports and Kambi give $14.66 EV/revenue and $12.54 EV/issuer-adjusted EBITDA diagnostics; they are not blended with DCF.

## Historical research

The December 27 student edition and its older HOLD conclusion remain preserved in repository history and the original research files. **They are superseded for the current project by the December 28 model and this README.** Do not use `phase12_model.py`, `validation_model.py`, `archived_method_a.py`, or `research/final_investment_conclusion.md` as the current valuation.

## Limitations

Model and market inputs are frozen, not live. Rights cash timing and renewals, year-end cash and diluted claims, historical Option B ROIC, beta estimation and peer normalization remain uncertain. The prior publication audit did not constitute independent assurance; the current work is an educational, AI-assisted student project. No private workbook or application materials are published. Not personalized investment advice.
