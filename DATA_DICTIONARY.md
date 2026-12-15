# 字段字典 / Data Dictionary

所有时间为 UTC，每个标的一小时一行，共 33 列。

| # | 字段 / Column | 类型 | 单位 | 中文说明 | Description |
|---:|---|---|---|---|---|
| 1 | `hour_utc` | string | UTC | 整点时间，格式 `YYYY-MM-DD HH:MM:SS` | Hour timestamp |
| 2 | `inst_id` | string | — | OKX 合约 ID，如 `BTC-USDT-SWAP` | OKX swap ID |
| 3 | `asset_group` | string | — | `crypto_major` / `crypto_alt` / `us_equity` / `commodity` | Asset group |
| 4 | `us_session` | string | ET | `PRE` / `RTH` / `AH` / `CLOSED` | US equity session |
| 5 | `quality_flag` | string | — | `OK` / `PARTIAL_NULL` / `MISSING_SNAPSHOT` | Data quality |
| 6 | `last_px` | float | 报价币 | 整点最新成交价 | Last price |
| 7 | `ret_1h_bps` | float | bps | 过去 1 小时收益 | 1h return |
| 8 | `fwd_ret_1h` | float | bps | 未来 1 小时收益（研究标签） | Forward 1h return |
| 9 | `fwd_ret_4h` | float | bps | 未来 4 小时收益（研究标签） | Forward 4h return |
| 10 | `fwd_ret_24h` | float | bps | 未来 24 小时收益（研究标签） | Forward 24h return |
| 11 | `fwd_ret_72h` | float | bps | 未来 72 小时收益（研究标签） | Forward 72h return |
| 12 | `spread_bps` | float | bps | 一档点差 `(ask-bid)/mid*1e4` | Bid-ask spread |
| 13 | `spread_rank` | float | 0–1 | 该小时横截面点差分位 | Cross-sectional spread rank |
| 14 | `quote_imbalance` | float | -1–1 | `(bid_sz-ask_sz)/(bid_sz+ask_sz)` | Book imbalance |
| 15 | `microprice_dev_bps` | float | bps | 微价相对中价的偏离 | Microprice deviation |
| 16 | `basis_bps` | float | bps | 最新价相对指数价基差 | Last vs index basis |
| 17 | `mark_basis_bps` | float | bps | 标记价相对指数价基差 | Mark vs index basis |
| 18 | `index_stale` | int | 0/1 | 指数价连续 ≥3 小时不变 | Index price stale |
| 19 | `funding_8h_bps` | float | bps | 当期 8 小时资金费 | 8h funding rate |
| 20 | `funding_ann_pct` | float | % | 年化资金费 = funding × 3 × 365 × 100 | Annualized funding |
| 21 | `hours_to_funding` | float | 小时 | 距下次结算 0–8 | Hours to next funding |
| 22 | `is_funding_hour` | int | 0/1 | 是否结算整点 | Funding settlement hour |
| 23 | `oi_usd` | float | USD | 持仓名义价值 | Open interest notional |
| 24 | `oi_chg_1h_pct` | float | % | 1 小时持仓变化 | 1h OI change |
| 25 | `oi_chg_24h_pct` | float | % | 24 小时持仓变化 | 24h OI change |
| 26 | `oi_chg_rank` | float | 0–1 | 该小时横截面持仓变化分位 | Cross-sectional OI rank |
| 27 | `oi_to_vol` | float | 倍数 | 持仓 / 成交量 | OI to volume |
| 28 | `ls_account_ratio` | float | 倍数 | 全体账户多空比（偏散户） | All-account long/short |
| 29 | `top_ls_pos_ratio` | float | 倍数 | 大户持仓多空比 | Top-trader long/short |
| 30 | `lsr_div_ratio` | float | 倍数 | `ls_account_ratio / top_ls_pos_ratio` | Retail vs top divergence |
| 31 | `lsr_div_zscore` | float | 标准差 | 该标的当月背离 Z 分数 | Within-month z-score |
| 32 | `crowding_score` | float | 标准差 | 资金费 + 持仓变化 + 背离的合成分 | Composite crowding |
| 33 | `flush_flag` | int | 0/1 | 持仓骤降 + 价格急跌 + 放量 | Deleveraging flush |

## 注意事项 / Notes

1. **前向收益是标签，不是特征。** `fwd_ret_*` 用了未来价格，直接当特征会前视（look-ahead）。
2. **尾部 null 是正常的。** 导出时刻之后的行情尚未发生，最后 1–3 天的 `fwd_ret_24h/72h` 为 null。
3. **`MISSING_SNAPSHOT` 行是刻意保留的。** 先看 `quality_flag` 再决定是否 `dropna()`，否则会静默缩短样本。
4. **`funding_ann_pct` 假设每天 3 次结算。** 若交易所改为 4 小时结算，年化会偏低。
5. **`index_stale=1` 时基差不可信。** 现货休市（如美股周末）指数不更新，`basis_bps` 会出现无意义的收敛。
6. **`us_session` 未处理美股节假日。**
