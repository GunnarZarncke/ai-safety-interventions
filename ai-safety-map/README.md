# AI safety map

Scatter plots that place AI safety intervention families and [PIBBSS 2026](https://pibbss.io/) projects on two axes:

- **X — Academic approach:** hard (math / logic) → soft (culture / worldview)
- **Y — Research maturity:** pre-paradigmatic intuition → mature deployment regime

Blue circles are intervention families from the broader AI safety literature. Red squares are PIBBSS 2026 project proposals.

![PIBBSS 2026 projects map](ai_safety_map_pibbss.png)

## Setup

```bash
cd ai-safety-map
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib
```

## Generate plots

Combined map (default):

```bash
python ai_safety_map.py --output ai_safety_map_both.png
```

Intervention families only, with trend arrows showing historical drift:

```bash
python ai_safety_map.py --dataset interventions \
  --output ai_safety_map_interventions.png --show-trends
```

PIBBSS projects only, with uncertainty bars (zoomed to bottom half of maturity axis, 1.5× fonts):

```bash
python ai_safety_map.py --dataset pibbss \
  --output ai_safety_map_pibbss.png --show-uncertainty --y-half bottom
```

The script prints the absolute path of the saved PNG.

## CLI options

| Flag | Default | Description |
|------|---------|-------------|
| `--dataset` | `both` | `interventions`, `pibbss`, or `both` |
| `--output` | `ai_safety_map.png` | Output file path |
| `--width` | `18` | Figure width in inches |
| `--height` | `13` | Figure height in inches |
| `--dpi` | `180` | Output resolution |
| `--label-scale` | `1.0` | Scale all point labels |
| `--show-trends` | off | Draw arrows from earlier to current positions (interventions) |
| `--show-uncertainty` | off | Draw error bars (PIBBSS projects) |
| `--y-half` | off | `bottom` or `top` — show half of the maturity axis |

When rendering PIBBSS with `--y-half`, labels and axis text are scaled 1.5×. Change `PIBBSS_LABEL_SCALE` at the top of `ai_safety_map.py` to adjust.

## Editing the data

All coordinates and labels live in `ai_safety_map.py`:

- `INTERVENTIONS` — intervention families; optional `start_x` / `start_y` for trend arrows
- `PIBBSS` — project proposals; optional `uncertainty_x` / `uncertainty_y` for error bars
- `X_LABELS` / `Y_LABELS` — axis tick labels

Coordinates are normalized to `[0, 1]` on both axes.

## Files

| File | Description |
|------|-------------|
| `ai_safety_map.py` | Plot generator and data |
| `ai_safety_map_both.png` | Combined interventions + PIBBSS map |
| `ai_safety_map_interventions.png` | Interventions with trend arrows |
| `ai_safety_map_pibbss.png` | PIBBSS projects with uncertainty bars |
