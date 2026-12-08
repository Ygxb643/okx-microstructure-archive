<a id="zh"></a>

# 跨资产永续合约微观结构归档

[中文](#zh) · [English](#en)

> 独立量化数据工程与微观结构研究 · 维护者 `Ygxb643`

35 个 OKX 永续合约的小时级**衍生**微观结构指标，UTC 对齐。覆盖加密主流币、山寨币，以及美股/贵金属永续（`NVDA-USDT-SWAP`、`TSLA-USDT-SWAP`、`XAU-USDT-SWAP`、`XAG-USDT-SWAP`）。

**只发布衍生统计量。** 原始报价、挂单量、持仓张数在导出前已剥离。没有实时行情、没有交易信号、不构成投资建议。

## 仓库内容

| 路径 | 内容 |
|---|---|
| `sample/sample.parquet` | 免费样本。当前为 17 小时预览（2026-12-07 15:00 → 2026-12-08 07:00 UTC），2026-12-15 替换为完整 7 天 |
| `DATA_DICTIONARY.md` | 字段含义、单位、计算公式 |
| `examples/quickstart.py` | 加载样本、校验时间网格、打印摘要 |
| `DISCLAIMER.md` | 使用许可与免责声明 |

## 快速开始

```bash
pip install pandas pyarrow
python examples/quickstart.py
```

预期输出 `595 rows x 21 cols`、`Instruments: 35`。

## 设计原则

1. **不转售原始报价。** `last_px`、`bid_px`、`ask_px`、`mark_px`、`index_px`、`bid_sz`、`ask_sz`、`oi_contracts`、`oi_ccy` 不出采集端；只发布不可逆的衍生指标。
2. **缺口显式化。** 每个数据集都建在完整的 `(hour_utc × inst_id)` 网格上，用 `quality_flag` 标记 `OK / PARTIAL_NULL / MISSING_SNAPSHOT`，`dropna()` 不会静默截断样本。
3. **只做静态研究。** 没有实时推送、没有信号、不构成建议。

## 月度研究包

- `2026-12`：采集起于 2026-12-07，仅有预览，不是完整月；
- `2027-01`：首份完整月度包，计划 **2027-02-02** 发布，附数据质量报告与一页微观结构简报。

## 许可

个人与学术研究使用，需署名。禁止商业转售或再分发编译后的数据集。详见 `DISCLAIMER.md`。

---

<a id="en"></a>

# Cross-Asset Perpetual Microstructure Archive

> Independent quantitative data engineering & microstructure research · Maintainer `Ygxb643`

Hourly, UTC-aligned **derived** microstructure metrics for 35 OKX perpetual swaps: crypto majors, altcoins, and cross-asset equity/metal perps (`NVDA-USDT-SWAP`, `TSLA-USDT-SWAP`, `XAU-USDT-SWAP`, `XAG-USDT-SWAP`).

**Derived statistics only.** Raw quotes, sizes and contract counts are stripped before export. No real-time feed, no trading signals, not investment advice.

## What's here

| Path | Content |
|---|---|
| `sample/sample.parquet` | Free sample. Currently the 17-hour preview (2026-12-07 15:00 → 2026-12-08 07:00 UTC); replaced by the full 7-day sample on 2026-12-15 |
| `DATA_DICTIONARY.md` | Field names, units, formulas |
| `examples/quickstart.py` | Load the sample, check grid integrity, print summaries |
| `DISCLAIMER.md` | Terms of use |

## Quickstart

```bash
pip install pandas pyarrow
python examples/quickstart.py
```

Expected: `595 rows x 21 cols`, `Instruments: 35`.

## Design principles

1. **No raw quote redistribution.** `last_px`, `bid_px`, `ask_px`, `mark_px`, `index_px`, `bid_sz`, `ask_sz`, `oi_contracts`, `oi_ccy` never leave the collector. Only non-reversible derived metrics are published.
2. **Explicit gaps.** Every dataset is built on a complete `(hour_utc × inst_id)` grid with `quality_flag` in `{OK, PARTIAL_NULL, MISSING_SNAPSHOT}`, so `dropna()` never silently truncates a sample.
3. **Static research only.** No live feed, no signals, no advice.

## Monthly research packs

- `2026-12`: collection started 2026-12-07; preview only, not a full month.
- `2027-01`: first full monthly pack, scheduled **2027-02-02**, with a data quality report and a one-page microstructure briefing.

## License

Personal and academic research use with attribution. Commercial redistribution or resale of compiled datasets is prohibited. See `DISCLAIMER.md`.
