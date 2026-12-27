# Sportradar equity research

Reproducible conditional equity valuation for Sportradar Group AG. **Research review draft, not an independently audited or published investment recommendation.** The reference market date is 24 December 2026.

## Run locally (Python 3.11+, standard library)

```sh
python validation_model.py
python archived_method_a.py
```

The first script reconstructs the Phase 1–9 working Method B and three joint stresses, historical/peer FCF arithmetic, original Method B base, and synthetic matched-payment equivalence. The second reproduces the withdrawn historical Method A scenarios. Local execution passed 19 arithmetic assertions and one invalid-rate guard for Method B, plus four archival arithmetic checks for Method A. The committed code blobs were verified against the locally executed files. These are replication checks, not validation of future economics.

## Research and limitations

See `research/phase_01_03_validation_gate.md`, the Phase 4–6 research notes, and `research/phase_07_09_validation.md`. All inputs are conditional. Cash flows are EUR millions and share prices are USD; scenarios are not probabilities. No confidential contract costs were invented. Remaining gates: actual rights payment schedules, S&P cash bridge, terminal economics, independent raw price history/global risk benchmark, exact excess cash and dilution, PM standalone economics, peer acquisition scope, actual risk-matched equivalence, independent review.

The report uses a private working workbook and an approved report template; those documents and licensed artwork are not published here. No final rating or approved target.

## Phase 11–12 update (conditional; supersedes prior working valuation)

Run `python phase12_model.py` for the new scenario/reverse-DCF and forward wealth illustrations. 27 arithmetic assertions and two invalid-input guards passed locally, and the committed blob matched the local file. See `research/phase_11_12_audit.md`. The audit publication gate FAILS; no final recommendation and no Phase 13 approval. Previous scripts remain archival.
