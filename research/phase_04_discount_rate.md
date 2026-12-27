# Phase 4 — Discount rate validation (2026-12-24 reference)

Status BOUNDED, not final WACC. Recomputed 60 monthly EUR and USD simple returns from stored Nov 2021–Nov 2026 prices; partial December excluded. SPY adjusted close and month-end FX sources reopened; SRAD Digrin endpoint inaccessible on recheck, so raw SRAD prices and alternative global index regression are outstanding. EUR conversion is stock and benchmark USD prices divided by USD per EUR. S&P 500 is a proxy, not the global market portfolio.

| Months | EUR beta | EUR R² | USD beta |
|---|---:|---:|---:|
| 12 | -1.4044 | .1231 | -1.3896 |
| 24 | -.2274 | .0057 | -.4810 |
| 36 | .9633 | .0719 | .6209 |
| 48 | 1.3946 | .1568 | 1.2732 |
| 60 | 1.7157 | .2530 | 1.6074 |

60-month SE .38716, OLS 95% CI [.94075, 2.49072]; leave-one-out range [1.45295, 2.01768]. Short negative betas unstable, not a defensible negative hurdle rate. Global broad sector levered betas: information services 1.02 (86 firms), entertainment 1.01 (733 firms); cash-corrected unlevered .87/.98. These are broad cross-checks, not rights-normalized direct peers. EUR AAA 10-year spot 3.30% Dec23; Damodaran US implied ERP 4.62% Dec1; alternative 4.84% after 22bp default spread adjustment. ERP remains proxy for mature equity risk, not independent EUR global estimate.

Working heuristic shrinks 60m beta 2/3 toward observed estimate and 1/3 toward 1 =1.47716. CAPM 10.12446%; alternative adjusted ERP 10.44944%. No drawn bank debt as of Q3; operating rights and leases excluded from financing weights. Not a validated optimal beta or risk range. 9–12% stress band, no forced final selection.

17% terminal pre-award cash margin (phase 1–3 comparison), original claims/FX/shares: current value $15.53 at 9%, $13.18 at shrinkage rate, $12.62 at adjusted ERP, $11.48 at original 11.2267%, $10.53 at 12%. Constant-claims 12-month comparison $13.94 at shrinkage rate. No final target. Same-rate 17% replication check passed.

Sources:
- https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/html/index.en.html
- https://econly.org/en/markets/bond-yields/
- https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm
- https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/BetasGlobal.html
- https://www.digrin.com/stocks/detail/SPY/price
- https://www.digrin.com/stocks/detail/SRAD/price (unavailable on this recheck)
- https://currency-converter.live/exchange-rate-history/eur-usd
