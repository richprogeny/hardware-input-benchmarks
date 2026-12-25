#!/usr/bin/env python3
"""Zero-dependency CLI to analyze input event intervals, polling Hz, and bounce/chatter."""

import argparse
import csv
import json
import statistics
import sys


def analyze_timestamps_ms(timestamps_ms: list[float], bounce_threshold_ms: float) -> dict:
    if len(timestamps_ms) < 2:
        raise ValueError("Need at least 2 timestamps in milliseconds.")
    ordered = sorted(timestamps_ms)
    deltas = [ordered[i] - ordered[i - 1] for i in range(1, len(ordered)) if ordered[i] > ordered[i - 1]]
    if not deltas:
        raise ValueError("Timestamps must increase monotonically.")
    avg_dt = statistics.mean(deltas)
    med_dt = statistics.median(deltas)
    min_dt = min(deltas)
    max_dt = max(deltas)
    stdev_dt = statistics.stdev(deltas) if len(deltas) > 1 else 0.0
    bounce_count = sum(1 for d in deltas if d < bounce_threshold_ms)
    return {
        "events": len(ordered),
        "intervals": len(deltas),
        "estimated_polling_hz": round(1000.0 / avg_dt, 1),
        "median_interval_ms": round(med_dt, 3),
        "min_interval_ms": round(min_dt, 3),
        "max_interval_ms": round(max_dt, 3),
        "jitter_stdev_ms": round(stdev_dt, 3),
        "bounce_threshold_ms": bounce_threshold_ms,
        "bounce_events": bounce_count,
        "status": "FAIL" if bounce_count > 0 else "PASS",
    }


def main():
    parser = argparse.ArgumentParser(description="Analyze input polling cadence & switch bounce intervals.")
    parser.add_argument("--input", help="CSV file with one numeric column of millisecond timestamps (optional header).")
    parser.add_argument("--threshold-ms", type=float, default=25.0, help="Bounce/chatter threshold in ms (default: 25).")
    parser.add_argument("--self-test", action="store_true", help="Run built-in verification test.")
    args = parser.parse_args()

    if args.self_test:
        clean = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
        r_clean = analyze_timestamps_ms(clean, 0.5)
        assert r_clean["estimated_polling_hz"] == 1000.0 and r_clean["status"] == "PASS", r_clean
        chatter = [0.0, 120.0, 134.0, 300.0, 450.0]
        r_bad = analyze_timestamps_ms(chatter, 25.0)
        assert r_bad["bounce_events"] == 1 and r_bad["status"] == "FAIL", r_bad
        print(json.dumps({"self_test": "OK", "clean_1000hz": r_clean, "bounce_sample": r_bad}, indent=2))
        return

    if not args.input:
        parser.error("Provide --input <file.csv> or --self-test")

    ts = []
    with open(args.input, "r", encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if not row:
                continue
            try:
                ts.append(float(row[0].strip()))
            except ValueError:
                continue
    print(json.dumps(analyze_timestamps_ms(ts, args.threshold_ms), indent=2))


if __name__ == "__main__":
    main()
