# Data Dictionary

All timestamps are UTC. One row per instrument per hour.

| Column | Type | Unit / Formula | Description |
|---|---|---|---|
| `hour_utc` | datetime64[ns, UTC] | UTC | Hourly snapshot timestamp |
| `inst_id` | string | — | OKX perpetual swap ID |
| `asset_group` | string | — | `Crypto_Major` / `Crypto_Alt` / `CrossAsset_Equity_Metal` |
| `us_market_session` | string | ET | `US_REGULAR` (Mon–Fri 09:30–16:00 ET) or `US_CLOSED` |
| `quality_flag` | string | — | `OK` / `PARTIAL_NULL` / `MISSING_SNAPSHOT` |
| `spread_bps` | float | bps | `(ask - bid) / mid * 10000` |
| `spread_pct_rank` | float | 0–1 | Within-month percentile rank of spread per instrument |
| `basis_bps` | float | bps | Last price vs index price |
| `mark_basis_bps` | float | bps | Mark price vs index price |
| `funding_8h_bps` | float | bps | 8-hour funding rate in bps |
| `funding_ann_pct` | float | % | `funding_rate * 3 * 365 * 100` |
| `oi_usd` | float | USD | Open interest notional |
| `oi_chg_1h_pct` | float | % | 1-hour change in `oi_usd` (missing hours stay NaN) |
| `oi_chg_24h_pct` | float | % | 24-hour change in `oi_usd` |
| `vol_usd_24h` | float | USD | 24-hour trading volume |
| `oi_to_vol24h_ratio` | float | ratio | `oi_usd / vol_usd_24h` |
| `ls_account_ratio` | float | ratio | All-account long/short ratio (retail-skewed) |
| `top_ls_pos_ratio` | float | ratio | Top-trader position long/short ratio |
| `lsr_div_ratio` | float | ratio | `ls_account_ratio / top_ls_pos_ratio` |
| `lsr_div_log` | float | log | `ln(lsr_div_ratio)` |
| `lsr_div_zscore` | float | z-score | Within-month z-score of `lsr_div_log` per instrument |

## Notes

- `MISSING_SNAPSHOT` rows exist so gaps are explicit. Do not drop them before
  computing rolling statistics unless you intend to bridge gaps.
- `funding_ann_pct` assumes 3 funding settlements per day.
- `us_market_session` ignores US market holidays.
