# OKX Cross-Market Perpetual Microstructure Dataset (7-Day Sample)

English | [中文](README.zh.md)

> Hourly point-in-time microstructure dataset covering OKX crypto, US equity (`NVDA`/`TSLA`), and commodity (`XAU`) perpetual swaps — including order-book imbalance, basis, funding, open interest, and OKX retail-vs-whale positioning ratios.

A cross-market, hourly wide table for quantitative researchers. This repository ships the complete 7-day free sample (`2026-12-08 00:00 UTC` to `2026-12-14 23:00 UTC`): **168 hours × 35 instruments = 5,880 rows × 33 columns**, ready for cross-asset liquidity, funding-squeeze, and order-book-sentiment research.

---

## 1. Free Sample vs Monthly Pack

| Version | Coverage | Contents |
|---|---|---|
| **Free sample (this repo)** | 7 days (168 hours) | One 33-column Parquet file plus this documentation |
| **Monthly full pack** | Full month (~720–744 hours) | 33-column Parquet + event table (`EVENTS`) + market briefing (`BRIEFING`) + full quality report (`QUALITY_REPORT`); one-time purchase, no subscription |

---

## 2. Comparison with Existing Sources

We tested public and commercial sources before building this dataset:

| Source | Coverage | Observations | What this dataset adds |
|---|---|---|---|
| **Aperiodic** (`aperiodic.io`) | 220+ microstructure metrics across Binance / OKX / Hyperliquid and RWA perps | Free tier covers some symbols from 2026 Q3; paid plans from $199/month | Focused on **OKX retail-vs-whale positioning ratios**, with Chinese-language event notes and a one-time monthly pack |
| **HuggingFace `linxy/USDT-M_Perpetual_Futures`** | Binance-wide OHLCV + OI + long/short ratio + funding | `BTCUSDT` 1h files stop updating at `2026-09-17`; no US equity or gold perps | Continuous hourly updates, aligned on one timeline across crypto, US equity, and gold perps |
| **This dataset (`okx-microstructure-archive`)** | **35 OKX perpetual swaps** (crypto majors, high-volatility alts, US equity / commodity perps) | Incremental series starts `2026-12-07 15:00 UTC`; no raw L2/L3 tick-by-tick order flow | 33-column point-in-time single wide table with precomputed forward returns and sentiment/crowding derivatives |

> *Competitor information is as of `2026-12-14`; refer to each vendor's own site for current terms.*

---

## 3. Sample Overview and Schema (33 Columns)

- **File**: `sample/okx_microstructure_2026_12_08_2026_12_15_sample7d.parquet`
- **Window**: `2026-12-08 00:00:00 UTC` — `2026-12-14 23:00:00 UTC` (left-closed, right-open: `--start 2026-12-08 --end 2026-12-15`)
- **Shape**: `5,880` rows × `33` columns (35 instruments × 168 hours; see the quality report for details) — `crypto_major`: 2 / `crypto_alt`: 29 / `us_equity`: 2 / `commodity`: 2

> This table does not include raw bid/ask prices or raw order sizes. Order-book pressure is represented by `quote_imbalance` and `microprice_dev_bps`.

| Category | Count | Exact columns | Description |
|---|---:|---|---|
| **Identifiers** | 5 | `hour_utc`, `inst_id`, `asset_group`, `us_session`, `quality_flag` | Hour (UTC), instrument ID, asset class, US session label, data quality status |
| **Price** | 2 | `last_px`, `ret_1h_bps` | Last traded price at the hour, trailing 1h return (bps) |
| **Forward labels** | 4 | `fwd_ret_1h`, `fwd_ret_4h`, `fwd_ret_24h`, `fwd_ret_72h` | Forward returns computed from **`last_px`**, not mark price |
| **Order book** | 4 | `spread_bps`, `spread_rank`, `quote_imbalance`, `microprice_dev_bps` | Top-of-book spread (bps), cross-sectional spread rank, bid/ask size imbalance, microprice deviation (bps) |
| **Basis** | 3 | `basis_bps`, `mark_basis_bps`, `index_stale` | Perp-vs-index basis, mark-vs-index basis, index staleness flag |
| **Funding** | 4 | `funding_8h_bps`, `funding_ann_pct`, `hours_to_funding`, `is_funding_hour` | 8h funding rate (bps), annualised rate (%), hours to next settlement, settlement-hour flag |
| **Open interest** | 5 | `oi_usd`, `oi_chg_1h_pct`, `oi_chg_24h_pct`, `oi_chg_rank`, `oi_to_vol` | OI notional (USD), 1h/24h OI change, cross-sectional OI change rank, OI-to-volume ratio |
| **Sentiment** | 4 | `ls_account_ratio`, `top_ls_pos_ratio`, `lsr_div_ratio`, `lsr_div_zscore` | OKX all-account long/short ratio, top-trader positioning ratio, retail-vs-whale divergence and its z-score |
| **Derived** | 2 | `crowding_score`, `flush_flag` | Composite crowding score, deleveraging / squeeze flag |

---

## 4. Data Quality and Known Boundaries

1. **Continuity and `quality_flag`** — this sample is complete for `168/168` hours. Any collector or network gap is reported explicitly in the pack's `QUALITY_REPORT`. Each row carries `OK` / `PARTIAL_NULL` / `MISSING_SNAPSHOT`; sample distribution: `OK` = 100.0%, `PARTIAL_NULL` = 0.0%, `MISSING_SNAPSHOT` = 0.0%.
2. **Trailing nulls in forward labels** — forward returns are computed on an extended window and then sliced to the 7-day range; the tail is therefore naturally null (not missing collection):
   - `fwd_ret_1h` null: `0.0%`
   - `fwd_ret_4h` null: `1.2%`
   - `fwd_ret_24h` null: `13.1%`
   - `fwd_ret_72h` null: `41.7%`
3. **Cross-market characteristics (not collection defects)**
   - **`XAU-USDT-SWAP` funding is always `0`** (weekdays and weekends).
   - **`NVDA-USDT-SWAP` weekend funding is `0`**: normal accrual during US regular hours; set to `0.0%` once the weekend closure begins.
   - **`TSLA-USDT-SWAP` top of book is thin**: mean combined bid+ask size over the full week is about **`3.6` contracts**; size-aware backtests should model impact.
   - **Weekend activity**: on Saturday–Sunday (48h), mean hourly OI change for `NVDA`, `TSLA`, `XAU` is **86%–88% lower** than on weekdays.

---

## 5. Quick Start

```python
import pandas as pd

df = pd.read_parquet("sample/okx_microstructure_2026_12_08_2026_12_15_sample7d.parquet")
print(df.shape)
print(df["quality_flag"].value_counts())
print(df.groupby("asset_group")["inst_id"].nunique())
```

Run `python examples/quickstart.py` for a more complete integrity and summary check.

---

## 6. Full Archive & Custom Feeds

The file in this repo is the **free 7-day preview** (`2026-12-08 00:00` → `2026-12-14 23:00 UTC`, 35 instruments × 168 hours, 33 columns).

Our collection pipeline has been taking an hourly snapshot of 35 OKX perpetual swaps since **`2026-12-07 15:00 UTC`**:
top-of-book (price + size), basis, mark/index price, open interest, funding, retail/whale long-short ratios, and derived fields.
As of `2026-12-15` it has run **180 consecutive hours, 6,300 rows, with no gaps**.

Available on request:

| Type | Contents |
|---|---|
| Monthly full pack | Parquet, 33 columns, one row per hour, with `quality_flag` and data dictionary |
| Continuous history | Multi-month stitched history from `2026-12` onward (we cannot supply anything before `2026-12`; it was not collected) |
| Custom symbols / fields | Discuss the universe and fields you need |

The first monthly full pack is planned for **February 2027**.

**Contact**: `maramistmaso@gmail.com` (please put "data pack" in the subject), or open a GitHub issue.

---

## 7. License & Disclaimer

* For academic and quantitative research only; not investment or trading advice.
* Redistribution or resale of the compiled dataset, in whole or in part, is prohibited. Derived research or charts should cite the source.
* A paid monthly archive is licensed for the buyer's own research use under separate terms; the same no-redistribution rule applies.
* Full terms: [DISCLAIMER.md](DISCLAIMER.md).
