# 字段字典 / Data Dictionary

所有时间为 UTC，每个标的一小时一行。

| 字段 / Column | 类型 | 单位 / 公式 | 中文说明 | Description |
|---|---|---|---|---|
| `hour_utc` | datetime64[ns, UTC] | UTC | 整点快照时间 | Hourly snapshot timestamp |
| `inst_id` | string | — | 合约 ID，如 `BTC-USDT-SWAP` | OKX perpetual swap ID |
| `asset_group` | string | — | 资产分组：`Crypto_Major` / `Crypto_Alt` / `CrossAsset_Equity_Metal` | Asset group |
| `us_market_session` | string | ET | 美股时段：`US_REGULAR`（周一至周五 09:30–16:00 ET）或 `US_CLOSED` | US equity session |
| `quality_flag` | string | — | 数据质量：`OK` / `PARTIAL_NULL` / `MISSING_SNAPSHOT` | Quality flag |
| `spread_bps` | float | bps | 买卖价差，`(ask-bid)/mid*10000` | Bid-ask spread |
| `spread_pct_rank` | float | 0–1 | 该标的当月点差百分位 | Within-month spread percentile |
| `basis_bps` | float | bps | 最新价与指数价的基差 | Last vs index basis |
| `mark_basis_bps` | float | bps | 标记价与指数价的基差 | Mark vs index basis |
| `funding_8h_bps` | float | bps | 8 小时资金费（基点） | 8h funding rate in bps |
| `funding_ann_pct` | float | % | 年化资金费 `funding_rate*3*365*100` | Annualized funding |
| `oi_usd` | float | USD | 持仓名义价值 | Open interest notional |
| `oi_chg_1h_pct` | float | % | 1 小时持仓变化（缺口保持 NaN） | 1h OI change |
| `oi_chg_24h_pct` | float | % | 24 小时持仓变化 | 24h OI change |
| `vol_usd_24h` | float | USD | 24 小时成交额 | 24h volume |
| `oi_to_vol24h_ratio` | float | 倍数 | 持仓/成交额，衡量沉淀程度 | OI to volume ratio |
| `ls_account_ratio` | float | 倍数 | 全体账户多空比（偏散户） | All-account long/short |
| `top_ls_pos_ratio` | float | 倍数 | 大户持仓多空比 | Top-trader long/short |
| `lsr_div_ratio` | float | 倍数 | 散户/大户多空比背离 | Retail vs top divergence |
| `lsr_div_log` | float | 对数 | `ln(lsr_div_ratio)` | Log divergence |
| `lsr_div_zscore` | float | 标准差 | 该标的当月 Z 分数 | Within-month z-score |

## 注意事项 / Notes

- `MISSING_SNAPSHOT` 行是刻意保留的：先看 `quality_flag` 再决定是否 `dropna()`，否则会静默缩短样本。
  `MISSING_SNAPSHOT` rows are intentional; check `quality_flag` before dropping anything.
- `funding_ann_pct` 假设每天 3 次资金费结算。
- `us_market_session` 未处理美股节假日。
