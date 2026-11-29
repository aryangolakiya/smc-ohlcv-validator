import csv
import sys
from datetime import datetime

def validate_ohlcv(file_path):
    """
    Validates historical OHLCV CSV data for missing values, 
    invalid candle highs/lows, and timestamp continuity.
    """
    issues = []
    valid_rows = 0

    try:
        with open(file_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            required_cols = {'timestamp', 'open', 'high', 'low', 'close'}
            
            if not required_cols.issubset(set(reader.fieldnames or [])):
                print(f"Error: CSV must contain columns: {required_cols}")
                return

            prev_time = None
            for idx, row in enumerate(reader, start=2):
                try:
                    o = float(row['open'])
                    h = float(row['high'])
                    l = float(row['low'])
                    c = float(row['close'])
                    ts = row['timestamp'].strip()

                    if h < max(o, c) or l > min(o, c) or h < l:
                        issues.append(f"Row {idx}: Invalid candle range (O:{o}, H:{h}, L:{l}, C:{c})")

                    if prev_time and ts <= prev_time:
                        issues.append(f"Row {idx}: Out-of-order or duplicate timestamp ({ts})")

                    prev_time = ts
                    valid_rows += 1
                except ValueError:
                    issues.append(f"Row {idx}: Non-numeric price value detected")

        print(f"Scan complete: {valid_rows} rows checked.")
        if issues:
            print(f"Found {len(issues)} issue(s):")
            for err in issues[:10]:
                print(f" - {err}")
        else:
            print("Status: Clean dataset. Ready for backtesting.")

    except FileNotFoundError:
        print(f"File not found: {file_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validator.py <path_to_ohlcv.csv>")
    else:
        validate_ohlcv(sys.argv[1])
