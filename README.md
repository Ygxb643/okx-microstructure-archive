# Cross-Asset Perpetual Microstructure Archive

> Independent quantitative data engineering & microstructure research.
> Maintainer: `Ygxb643`

Hourly, UTC-aligned **derived** microstructure metrics for 35 OKX perpetual
swaps: crypto majors, altcoins, and cross-asset equity/metal perps
(`NVDA-USDT-SWAP`, `TSLA-USDT-SWAP`, `XAU-USDT-SWAP`, `XAG-USDT-SWAP`).

**Derived statistics only.** Raw quotes, sizes and contract counts are stripped
before export. No real-time feed, no trading signals, not investment advice.

## What is in this repository

| Path | Content |
|---|---|
| `sample/sample.parquet` | Free sample. Currently the 17-hour preview (2026-12-07 15:00 → 2026-12-08 07:00 UTC); replaced by the full 7-day sample on 2026-12-15 |
| `DATA_DICTIONARY.md` | Field names, units, formulas |
| `examples/quickstart.py` | Loads the sample, checks grid integrity, prints summaries |
| `DISCLAIMER.md` | Terms of use |

The full 7-day free sample will replace the 17-hour preview after
**2026-12-15**, when a full week of hourly snapshots exists.

## Quickstart

```bash
pip install pandas pyarrow
python examples/quickstart.py
```

## Design principles

1. **No raw quote redistribution.** `last_px`, `bid_px`, `ask_px`, `mark_px`,
   `index_px`, `bid_sz`, `ask_sz`, `oi_contracts`, `oi_ccy` never leave the
   collector. Only non-reversible derived metrics are published.
2. **Explicit gaps.** Every dataset is built on a complete
   `(hour_utc × inst_id)` grid with `quality_flag` in
   `{OK, PARTIAL_NULL, MISSING_SNAPSHOT}`, so `dropna()` never silently
   truncates a sample.
3. **Static research only.** No live feed, no signals, no advice.

## Monthly research packs

- `2026-12`: collection started 2026-12-07; preview only, not a full month.
- `2027-01`: first full monthly pack, scheduled **2027-02-02**, with a data
  quality report and a one-page microstructure briefing.

## License

Personal and academic research use with attribution. Commercial redistribution
or resale of compiled datasets is prohibited. See `DISCLAIMER.md`.
