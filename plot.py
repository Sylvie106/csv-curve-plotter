"""Render one to four numeric series from a UTF-8 CSV file."""
import argparse
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PALETTES = {
    "lagoon": ["#005F73", "#CA6702", "#0A9396", "#9B2226"],
    "berry": ["#0F4C5C", "#9A031E", "#E36414", "#5F0F40"],
    "ink": ["#0D1321", "#3E5C76", "#748CAB", "#1D2D44"],
}
STYLES = ["-", "--", "-.", ":"]
MARKERS = ["o", "s", "^", "D"]


def read_table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        names = [name.strip() for name in next(reader, [])]
        if not 2 <= len(names) <= 5 or not all(names) or len(set(names)) != len(names):
            raise ValueError("Expected one x and 1–4 y columns with distinct headers.")
        rows = []
        for line, fields in enumerate(reader, start=2):
            if not fields:
                continue
            if len(fields) != len(names):
                raise ValueError(f"Wrong column count on row {line}.")
            try:
                row = [float(value) for value in fields]
            except ValueError as exc:
                raise ValueError(f"Non-numeric value on row {line}.") from exc
            if not all(map(math.isfinite, row)):
                raise ValueError(f"Non-finite value on row {line}.")
            if rows and row[0] <= rows[-1][0]:
                raise ValueError(f"x must increase strictly on row {line}.")
            rows.append(row)
        if len(rows) < 2:
            raise ValueError("At least two samples are required.")
        return names, list(zip(*rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--out", type=Path, default=Path("out"))
    parser.add_argument("--palette", choices=PALETTES, default="lagoon")
    parser.add_argument("--xlabel")
    parser.add_argument("--ylabel", default="Value")
    args = parser.parse_args()
    try:
        names, columns = read_table(args.csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    args.out.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"pdf.fonttype": 42, "font.size": 10, "text.parse_math": False})
    fig, ax = plt.subplots(figsize=(6.3, 3.7), layout="constrained")
    x = columns[0]
    for i, y in enumerate(columns[1:]):
        ax.plot(x, y, label=names[i + 1], color=PALETTES[args.palette][i],
                lw=1.7, ls=STYLES[i], marker=MARKERS[i], markersize=5,
                markerfacecolor="white", markevery=max(1, len(x) // 10))
    ax.set(xlabel=args.xlabel or names[0], ylabel=args.ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#d7e1e3", lw=0.65)
    ax.set_axisbelow(True)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=len(names)-1,
              frameon=False, handlelength=3)
    for ext in ("png", "pdf", "svg"):
        path = args.out / f"{args.csv.stem}.{ext}"
        fig.savefig(path, dpi=300)
        print(path)
    plt.close(fig)


if __name__ == "__main__":
    main()
