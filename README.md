# Sportradar equity research — final student edition

**Closed 27 December 2026. HOLD / NEUTRAL (low confidence); conditional 12-month target $12.50.** Reference close $13.67 on 24 December. See [final research conclusion](research/final_investment_conclusion.md) for the rating convention and limitations.

## Reproduce the final valuation

Python 3.11+, standard library:

```sh
python phase12_model.py
```

The final target is the working retained-economic-wealth equivalent rounded to $0.50, not a forecast of actual repurchase or dividend policy. Current DCF $11.43; ex-payout illustration $12.15; retention equivalent $12.57. The model uses EUR millions and USD/share. Local execution: 27 arithmetic assertions and 2 guards passed; no independent external assurance.

## Historical versions and source record

- [Phase 11–12 audit](research/phase_11_12_audit.md)
- [Phase 7–9 validation](research/phase_07_09_validation.md)
- `validation_model.py` — prior conditional Method B
- `archived_method_a.py` — withdrawn historical Method A

Earlier research files and models are preserved. The publication audit gate remains failed, but the educational project is closed with explicit uncertainties. No private worksheets, personal data or issuer cover artwork are published in this public repository.
