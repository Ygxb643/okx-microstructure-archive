# OKX Cross-Market Perpetual Microstructure Dataset (7-Day Sample)

> Hourly point-in-time microstructure dataset covering OKX crypto, US equity (`NVDA`/`TSLA`), and commodity (`XAU`) perpetual swaps — including order-book imbalance, basis, funding, open interest, and OKX retail-vs-whale positioning ratios.

面向量化研究者的**跨市场永续合约微观结构小时级宽表**。本仓库提供完整 7 天免费样本（`2026-12-08 00:00 UTC` 至 `2026-12-14 23:00 UTC`，共 **168 个整点 × 35 个标的 = 5,880 行 × 33 列**），开箱即用于跨资产流动性、资金费率挤压与盘口情绪背离研究。

---

## 1. 免费样本 vs 月度付费包

| 版本 | 时间跨度 | 包含内容 |
|---|---|---|
| **免费样本（本仓库）** | 7 天（168 小时） | 单份 33 列 Parquet 样本文件与本说明文档 |
| **月度完整包** | 整月（约 720–744 小时） | 全月 33 列 Parquet + 事件表（`EVENTS`）+ 市场简报（`BRIEFING`）+ 完整质量报告（`QUALITY_REPORT`），一次性买断无订阅 |

---

## 2. 同类数据源对比

在构建本数据集前，我们对公开与商业数据源做了实测对比，供研究者按需选择：

| 数据源 | 覆盖与特征 | 实测情况与局限 | 本数据集的差异化定位 |
|---|---|---|---|
| **Aperiodic** (`aperiodic.io`) | 220+ 微观指标，覆盖 Binance / OKX / Hyperliquid 及 RWA 永续 | 免费层开放 `2026 Q3` 部分标的；商业订阅 `$199/月` 起 | 专注 **OKX 散户/大户双向持仓情绪指标**，提供中文事件解剖与月度一次性买断包 |
| **HuggingFace `linxy/USDT-M_Perpetual_Futures`** | 币安全市场 OHLCV + OI + 多空比 + 资金费 | 实测 `BTCUSDT` 1h 文件更新停在 `2026-09-17`，且不含美股/黄金永续 | 持续整点更新，在同一时间轴对齐加密、美股与黄金永续 |
| **本数据集 (`okx-microstructure-archive`)** | **35 个 OKX 永续合约**（加密主流 + 高波山寨 + 美股/大宗映射永续） | 增量序列始于 `2026-12-07 16:00 UTC`，不含原始 L2/L3 逐笔订单流 | 33 列 Point-in-Time 单表宽表，预计算多周期前向收益与情绪/拥挤衍生指标 |

> *注：竞品信息以对方官网为准，本表仅记录 `2026-12-14` 的实测情况。*

---

## 3. 样本概览与字段说明（33 列）

- **样本文件**：`sample/okx_microstructure_2026_12_08_2026_12_15_sample7d.parquet`
- **时间窗口**：`2026-12-08 00:00:00 UTC` — `2026-12-14 23:00:00 UTC`（导出区间左闭右开：`--start 2026-12-08 --end 2026-12-15`）
- **数据规模**：`5,880` 行 × `33` 列（35 标的 × 168 小时；以实际质量报告为准）（`crypto_major`: 2 / `crypto_alt`: 29 / `us_equity`: 2 / `commodity`: 2）

> 本表不含原始买卖报价与原始挂单量，盘口压力以 `quote_imbalance`（挂单失衡）和 `microprice_dev_bps`（微价偏离）表示。

| 类别 | 数量 | 精确字段名 | 说明 |
|---|---:|---|---|
| **标识** | 5 | `hour_utc`, `inst_id`, `asset_group`, `us_session`, `quality_flag` | 整点 UTC 时间、合约代码、资产大类、美股交易时段标签、数据质量状态 |
| **价格** | 2 | `last_px`, `ret_1h_bps` | 整点最新成交价、过去 1 小时收益率（bps） |
| **前向标签** | 4 | `fwd_ret_1h`, `fwd_ret_4h`, `fwd_ret_24h`, `fwd_ret_72h` | **基于 `last_px`（最新成交价）计算**的未来 1/4/24/72 小时前向收益率，非标记价 |
| **盘口** | 4 | `spread_bps`, `spread_rank`, `quote_imbalance`, `microprice_dev_bps` | 一档点差（bps）、点差排序分位、买卖一档挂单失衡、微价偏离（bps） |
| **基差** | 3 | `basis_bps`, `mark_basis_bps`, `index_stale` | 永续相对现货指数基差、标记价基差、现货指数停滞标记 |
| **资金费** | 4 | `funding_8h_bps`, `funding_ann_pct`, `hours_to_funding`, `is_funding_hour` | 8 小时口径资金费率（bps）、年化费率（%）、距下次结算小时数、是否结算整点 |
| **持仓** | 5 | `oi_usd`, `oi_chg_1h_pct`, `oi_chg_24h_pct`, `oi_chg_rank`, `oi_to_vol` | 美元名义持仓、1h/24h 持仓变化率、持仓变动排序、持仓成交比 |
| **情绪** | 4 | `ls_account_ratio`, `top_ls_pos_ratio`, `lsr_div_ratio`, `lsr_div_zscore` | OKX 散户账户多空比、大户持仓多空比、散户/大户背离比及其 Z-Score |
| **衍生** | 2 | `crowding_score`, `flush_flag` | 综合拥挤度评分、潜在出清/挤压异动标记 |

---

## 4. 数据质量与已知边界

1. **时间连续性与质量标记（`quality_flag`）**
   - 本样本 `168/168` 小时完整；若采集器或网络异常导致缺口，均会在完整包的 `QUALITY_REPORT` 中显式标出。
   - 每行通过 `quality_flag` 标记 `OK` / `PARTIAL_NULL` / `MISSING_SNAPSHOT` 三种状态。本样本分布：`OK` = 100.0%，`PARTIAL_NULL` = 0.0%，`MISSING_SNAPSHOT` = 0.0%。
2. **前向收益标签（`fwd_ret_*`）的尾部 `null` 说明**
   - 所有前向收益基于 `last_px` 在扩展时间窗口上计算后再按 7 天区间切片。因导出时刻之后的未来行情尚未发生，尾部窗口标签自然为 `null`（非采集缺失）：
     - `fwd_ret_1h` 空值占比：`0.0%`
     - `fwd_ret_4h` 空值占比：`1.2%`
     - `fwd_ret_24h` 空值占比：`13.1%`
     - `fwd_ret_72h` 空值占比：`41.7%`
3. **跨市场品种的实测特征（非采集异常）**
   - **`XAU-USDT-SWAP` 资金费率恒为 `0`**：工作日与周末全时段均为 `0.0%`。
   - **`NVDA-USDT-SWAP` 周末休市资金费率为 `0`**：美股常规交易时段正常计提费率，进入周末休市窗口后交易所将费率设为 `0.0%`。
   - **`TSLA-USDT-SWAP` 一档盘口较薄**：据底层原始盘口快照统计，买一与卖一合计挂单量全周均值约为 **`3.6` 张**，大资金回测需考虑冲击成本。
   - **周末活动量特征**：周六至周日（48h）期间，`NVDA`、`TSLA`、`XAU` 的小时持仓变动幅度均值较工作日下降 **86%–88%**。

---

## 5. 快速加载

```python
import pandas as pd

df = pd.read_parquet("sample/okx_microstructure_2026_12_08_2026_12_15_sample7d.parquet")
print(df.shape)
print(df["quality_flag"].value_counts())
print(df.groupby("asset_group")["inst_id"].nunique())
```

---

## 6. Full Archive & Custom Feeds / 完整归档与定制数据

仓库中的 `sample7d.parquet` 是**免费 7 天预览版**（2026-12-08 00:00 → 2026-12-14 23:00 UTC，35 标的 × 168 小时，33 列）。

后台采集管道自 **2026-12-07 15:00 UTC** 起，每小时对 35 个 OKX 永续合约做一次快照：
一档盘口（价 + 量）、基差、标记价、指数价、持仓量、资金费、散户/大户多空比等。
截至 2026-12-15，已连续 180 小时、6,300 行、**无缺失**。

可以提供的增量：

| 类型 | 内容 |
|---|---|
| 月度完整包 | Parquet，33 列，每小时一行，含 `quality_flag` 与字段字典 |
| 连续历史 | 自 2026-12 起的多个月拼接（不拼接 2026-12 之前的区间，因为那时没有采集） |
| 定制字段/标的 | 需要哪些标的、哪些字段，可以谈 |

首个月度完整包计划在 **2027 年 2 月**发布。

**联系**：`maramistmaso@gmail.com`（标题请注明「数据包」）；也可以直接开 GitHub Issue。

---

## 7. License & Disclaimer

* 本数据仅供学术与量化策略研究使用，不构成任何投资或交易建议。
* 禁止直接转售或重新分发原始数据文件；基于本数据生成的衍生研究作品或图表需注明来源。
* 完整免责与使用条款详见 [DISCLAIMER.md](DISCLAIMER.md)。
