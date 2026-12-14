# CSV Curve Plotter

Turn a table with one x column and up to four y columns into a 300 dpi PNG, a vector PDF and an SVG. Distinct markers and line patterns help readers follow the curves in grayscale.

![Three example temperature curves with distinct markers](preview.png)

## Reproduce the example

Use Python 3.10 or newer. From the repository root, run

```sh
python -m pip install -r requirements.txt
python plot.py example.csv --xlabel "Position (mm)" --ylabel "Temperature (°C)"
```

Open `out/example.png`, `out/example.pdf` or `out/example.svg`. The [example table](example.csv) contains synthetic temperatures calculated for three heating rates in a flat slab. The preview above is a reduced copy of the PNG.

## Plot your data

Supply a UTF-8 CSV with a header row, a strictly increasing first column and at least two observations. Headers must be unique. Every row needs the same number of finite numeric values. The plotter connects observations in file order without fitting or smoothing.

```csv
seconds,Control,Sample
0,20,20
5,24,27
10,29,36
```

Save this as `run.csv`, then try

```sh
python plot.py run.csv --xlabel "Time (s)" --ylabel "Temperature (°C)" --palette berry --out charts
```

| Option | Default | Purpose |
| --- | --- | --- |
| `--xlabel` | First column name | Horizontal axis label |
| `--ylabel` | Value | Vertical axis label |
| `--palette` | lagoon | Choose lagoon, berry or ink |
| `--out` | out | Output directory, created if needed |

Each run replaces outputs with the same name. Choose a different directory to compare palettes.

## Tests

Run `python -m unittest discover -s tests -v` after installing the requirements. Tests use temporary directories and check all three output formats.

[MIT license](LICENSE)
