# Keystone Weekly Business Review: week 50 (2026-12-07 → 2026-12-13)

*Pre-launch WBR. Every network still runs on Atlas, so this WBR has two jobs: (1) watch the business metrics Keystone will move, so the baseline is understood before Wave 0, and (2) collect early evidence for the savings case. Peak weeks 46–52 are excluded from the Keystone baseline (FIN, DEP-13).*

## Callouts

1. **Carrier cancellations 8.4% (+0.5 pts WoW, −0.5 pts YoY).** Peak volume, as expected. **Early signal:** carriers already tendering through the new carrier gateway cancelled **6.1%** vs **9.6%** for EDI-batch carriers in the same lanes. Action: FIN and CAR to test whether this holds after controlling for carrier size (owner FIN, 2027-01-14). If it holds, it supports the cancellation target independently of the solver.
2. **Promise accuracy 89.7% (−0.8 pts WoW).** Driven by Northeast, at **85.2%**, after the 2026-12-08/09 snowstorm (3 sort-center closures). Other regions are within ±0.3 pts. No action for Keystone; noted as a known anomaly so it's excluded from the baseline.
3. **Planner overrides 4,150 a day (+260 WoW).** 41% are coded "carrier no-show". Atlas can't re-plan intraday, so every no-show is handled by hand. This is the exact workload Keystone targets. Action: NOC to tag no-show overrides by carrier from week 51 to size the pilot opportunity at FC-W03 (owner NOC, 2027-01-07).
4. **Guardrail breach (seasonal):** on-time departures 91.8%, against a 93.0% limit. Peak, and 0.6 pts better than last year's same week. Not Keystone-related (no Keystone change is live).

## Output metrics (network)

| Metric | Wk 50 | WoW | vs plan | YoY (wk 50 2025) | 6-wk trend (wk 45 → 50) | Owner |
|---|---|---|---|---|---|---|
| Middle-mile cost per package | $1.51 | +$0.03 | +$0.02 | +$0.04 | 1.40 · 1.43 · 1.46 · 1.47 · 1.48 · 1.51 | FIN |
| Carrier cancellation rate | 8.4% | +0.5 pts | +0.4 pts | −0.5 pts | 7.6 · 7.8 · 8.1 · 7.7 · 7.9 · 8.4 | CAR |
| Delivery promise accuracy | 89.7% | −0.8 pts | −0.8 pts | +0.8 pts | 91.4 · 91.0 · 90.6 · 90.9 · 90.5 · 89.7 | CPX |
| Manual planner overrides (per day) | 4,150 | +260 | n/a | −250 | 3,380 · 3,520 · 3,760 · 3,820 · 3,890 · 4,150 | NOC |
| Packages per day (average) | 6.1M | +0.4M | +0.1M | +0.5M | 3.9 · 4.4 · 5.2 · 5.5 · 5.7 · 6.1 | — |

## Input metrics

| Metric | Wk 50 | WoW | Keystone target | Owner |
|---|---|---|---|---|
| Linehaul load factor | 76% | +1 pt | ≥ 78% | PLN |
| Late-capacity utilization (released after 10:00, used the same day) | 9% | −2 pts | ≥ 60% | PLN |
| Tender lead time p90 | 8.1 h | −0.4 h | ≥ 14 h | TMS |
| Share of volume via carrier API | 31% | +3 pts | ≥ 70% at GA | CAR |

## Guardrails

| Metric | Wk 50 | Limit | OK? |
|---|---|---|---|
| On-time trailer departures | 91.8% | ≥ 93.0% | ⚠️ Seasonal (YoY +0.6 pts); not Keystone-caused |
| Planner overtime hours | 3,050 h | ≤ 2,310 h (baseline +10%) | ⚠️ Seasonal; the limit applies from Wave 0 hypercare |

## Segments (by future wave)

| Region (wave) | Cost/pkg | Cancellations | Promise | Overrides/day | Note |
|---|---|---|---|---|---|
| West (Waves 0–1) | $1.47 | 7.9% | 91.1% | 1,020 | Pilot region; 9 of 22 gateway carriers are West-heavy |
| Central (Wave 2) | $1.49 | 8.1% | 90.6% | 1,110 | |
| Southeast (Wave 3) | $1.50 | 8.6% | 90.2% | 900 | |
| Northeast (Wave 4) | $1.60 | 9.2% | 85.2% | 1,120 | Snowstorm 2026-12-08/09 |

## Anomalies

| Metric | Size | Cause | Owner | Status |
|---|---|---|---|---|
| NE promise accuracy | −4.5 pts vs other regions | Snowstorm; 3 SC closures | CPX | Explained; excluded from baseline |
| Cancellations, gateway vs EDI carriers | −3.5 pts | Hypothesis: faster tenders. Not yet controlled for carrier size. | FIN + CAR | Investigating, due 2027-01-14 |

*Variance threshold: ±0.5 pts for rates, ±3% for cost and volume. Definitions: [metrics-and-okrs](metrics-and-okrs.md).*
