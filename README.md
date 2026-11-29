# SMC OHLCV Validator

A lightweight, zero-dependency Python CLI tool for quantitative traders and Pine Script / MQL5 developers to validate historical OHLCV market data before running strategy backtests.

## Why This Exists
Corrupted candles (`High < Low`), duplicate timestamps, and formatting mismatches often break multi-year backtests on MetaTrader 5 and TradingView data exports. This utility catches anomalies locally in seconds.

## Quick Start

```bash
python validator.py sample_xauusd.csv
