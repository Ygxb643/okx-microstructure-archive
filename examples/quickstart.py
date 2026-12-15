#!/usr/bin/env python3
"""Load the free preview sample and run a few integrity + summary checks."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
# pick whichever parquet is in sample/ so the script survives monthly refreshes
_SAMPLES = sorted((ROOT / "sample").glob("*.parquet"))
SAMPLE = _SAMPLES[-1] if _SAMPLES else ROOT / "sample" / "sample.parquet"


def main() -> None:
    if not SAMPLE.exists():
        raise SystemExit(f"sample not found under {ROOT / 'sample'} (expected one *.parquet)")
    df = pd.read_parquet(SAMPLE)

    print("=== Dataset Overview ===")
    print(f"File       : {SAMPLE.name}")
    print(f"Shape      : {df.shape[0]:,} rows x {df.shape[1]} cols")
    if df.shape[1] != 33:
        print(f"[WARN] expected 33 columns, got {df.shape[1]}")
    print(f"Time Range : {df['hour_utc'].min()} -> {df['hour_utc'].max()}")
    print(f"Instruments: {df['inst_id'].nunique()} symbols")
    print(f"Quality    : {df['quality_flag'].value_counts().to_dict()}\n")

    # grid integrity: every instrument should have the same number of hours
    counts = df.groupby("inst_id")["hour_utc"].nunique()
    print(f"Hours per instrument: min={counts.min()} max={counts.max()}")
    if counts.nunique() > 1:
        print("[WARN] uneven hour counts -> gaps, check quality_flag")
    print()

    fwd = [c for c in df.columns if c.startswith("fwd_ret_")]
    if fwd:
        print("=== Forward-label null rate ===")
        for c in fwd:
            print(f"{c:<14}: {df[c].isna().mean() * 100:5.1f}% null")
        print()

    valid = df[df["quality_flag"] != "MISSING_SNAPSHOT"]

    if "spread_bps" in valid.columns:
        print("=== Top 5 Widest Median Bid-Ask Spread (bps) ===")
        keys = ["inst_id"] + (["asset_group"] if "asset_group" in valid.columns else [])
        top = (valid.groupby(keys)["spread_bps"]
               .median().sort_values(ascending=False).head(5))
        print(top.to_string(), "\n")

    cols = [c for c in ("ls_account_ratio", "top_ls_pos_ratio", "lsr_div_ratio")
            if c in valid.columns]
    if len(cols) == 3:
        print("=== Top 5 Retail vs Top-Trader L/S Divergence ===")
        top = (valid.groupby("inst_id")[cols].median().dropna()
               .sort_values("lsr_div_ratio", ascending=False).head(5))
        print(top.to_string())


if __name__ == "__main__":
    main()
