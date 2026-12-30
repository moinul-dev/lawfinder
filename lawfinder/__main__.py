"""Command line:  python -m lawfinder data.csv   (last column is the target)."""
import argparse
import csv

import numpy as np

from .search import find_laws


def main():
    p = argparse.ArgumentParser(prog="lawfinder", description=__doc__)
    p.add_argument("csv", help="CSV file with a header row; last column is the target")
    p.add_argument("--max-size", type=int, default=6, help="longest formula to try (default 6)")
    p.add_argument("--tol", type=float, default=1e-6, help="stop at this error (raise for noisy data)")
    args = p.parse_args()

    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    header, data = rows[0], np.array(rows[1:], dtype=float)
    laws = find_laws(data[:, :-1], data[:, -1], header[:-1], args.max_size, args.tol)

    print(f"{'size':>4}  {'error':>9}  formula for {header[-1]}")
    for law in laws:
        print(f"{law.size:>4}  {law.error:>9.2e}  {law}")


if __name__ == "__main__":
    main()
