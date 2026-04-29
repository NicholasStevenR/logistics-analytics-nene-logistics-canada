# Nene Logistics Canada -- Project 2 Analytics Writeup

**Analyst:** Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111 | github.com/nicholasstevenr
**Project:** Freight Cost & Transit Time Analysis -- Premium Transoceanic Carrier Profile | **Script:** `nene_project2_analytics.py`

---

## Overview

Pipeline examining the highest-cost carrier portfolio in this batch at $2,680 CAD monthly baseline -- reflecting premium transoceanic ocean freight lanes (Asia-Pacific, Europe, or Australia/NZ corridors) with a 25.1-day average transit time and peak transit of 28.3 days.

## Methodology

- **Language & Libraries:** Python 3, NumPy (seeded RNG `1537`), Matplotlib (Agg backend)
- **Reproducibility:** Seed `1537` guarantees identical chart output on every execution
- **Output:** 11.5 x 4 inches at 150 DPI | **Scope:** 24-month longitudinal dataset
- **Parameters:** Calibrated to realistic Canadian freight forwarding operating conditions

## Key Findings

Monthly costs peaked at $2,965 (M20) and troughed at $2,480 (M2), a $485 spread that is relatively contained given the premium positioning -- reflecting the pricing stability of contracted transoceanic carrier agreements versus spot market exposure. The 28.3-day TT peak (M15) is consistent with peak-season vessel congestion on long-haul lanes, while the $2,680 baseline represents a 37% premium over the budget carrier ($1,950) in exchange for 6.6 additional transit days and significantly greater service reliability and booking access.

## Reproducibility

```bash
python nene_project2_analytics.py
```
Output: `nene_project2_chart.png`

## Relevance to Nene Logistics Canada

Demonstrates carrier portfolio analysis for long-haul transoceanic freight -- the ability to justify premium carrier cost through transit time reliability, booking priority, and space guarantee analysis is a core advisory skill for freight forwarders managing client carrier selection on Asia-Canada and Europe-Canada trade lanes.

---
*Portfolio: github.com/nicholasstevenr*
