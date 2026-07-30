#!/usr/bin/env python3
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch


@dataclass(frozen=True)
class Point:
    name: str
    x: float
    y: float
    dataset: str
    start_x: Optional[float] = None
    start_y: Optional[float] = None
    uncertainty_x: Optional[float] = None
    uncertainty_y: Optional[float] = None


INTERVENTIONS = [
    Point("Embedded agency (2013–18)", .10, .10, "interventions", .08, .08),
    Point("Decision theory & logical uncertainty (2005–17)", .09, .06, "interventions", .08, .05),
    Point("Infra-Bayesianism (2020)", .19, .11, "interventions", .15, .07),
    Point("ELK (2021)", .29, .22, "interventions", .22, .10),
    Point("SLT / developmental interpretability (2023–24)", .19, .27, "interventions", .15, .09),
    Point("Mesa-optimization / inner alignment (2019)", .30, .31, "interventions", .16, .13),
    Point("Mechanistic interpretability (2017–20)", .27, .48, "interventions", .22, .26),
    Point("SAEs / feature discovery (2023)", .34, .55, "interventions", .28, .34),
    Point("AI control (2023–24)", .40, .65, "interventions", .36, .44),
    Point("Neural network verification (2010s)", .18, .84, "interventions", .16, .82),
    Point("SafeRL / shielded RL (2015–18)", .28, .75, "interventions", .24, .71),
    Point("Sandboxing / permissions / AI firewalls (2023–24)", .38, .80, "interventions", .36, .74),
    Point("Prompt-injection defense (2022)", .45, .75, "interventions", .42, .69),
    Point("Hardware security / kill switches (2024)", .49, .78, "interventions", .48, .73),
    Point("Scalable oversight: debate / IDA / RRM (2018)", .47, .48, "interventions", .33, .20),
    Point("Value learning / CIRL (2016)", .47, .36, "interventions", .36, .18),
    Point("Corrigibility (2015)", .33, .58, "interventions", .25, .15),
    Point("RLHF (2017)", .60, .58, "interventions", .45, .45),
    Point("Constitutional AI / RLAIF (2022)", .62, .72, "interventions", .53, .52),
    Point("Red-teaming (2022–23)", .60, .78, "interventions", .67, .62),
    Point("Capability / deception / persuasion evals (2023–25)", .62, .80, "interventions", .56, .55),
    Point("Preparedness frameworks (2023)", .72, .82, "interventions", .78, .66),
    Point("Safety cases (2023–24)", .72, .74, "interventions", .80, .58),
    Point("External audits (2024–25)", .74, .70, "interventions", .86, .55),
    Point("Watermarking / provenance (2023)", .70, .60, "interventions", .77, .48),
    Point("Governance theory (2010s–20s)", .88, .22, "interventions", .86, .12),
    Point("Institutional design (2020s)", .88, .32, "interventions", .90, .20),
    Point("International coordination (2020s)", .89, .45, "interventions", .91, .28),
    Point("Liability / insurance / audit markets (2023–25)", .86, .60, "interventions", .91, .43),
    Point("Model cards / system cards (2018 / 2023)", .78, .72, "interventions", .93, .70),
    Point("Regulation / EU AI Act-style compliance (2021–24)", .91, .83, "interventions", .94, .75),
    Point("Field-building & ecosystem maps (2010s)", .94, .65, "interventions", .95, .60),
    Point("Public deliberation / citizen assemblies (2023–25)", .95, .61, "interventions", .96, .55),
]

PIBBSS = [
    Point("Infra-Bayesianism — Vanessa Kosoy", .06, .21, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("Infra-Bayesian conceptual work — Ohad", .045, .075, "pibbss", uncertainty_x=.020, uncertainty_y=.020),
    Point("Human Inductive Biases Project — Chris Pang", .105, .135, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("Learning dynamics, predictors and debate — Stephan", .175, .225, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("SJ's theory of agency ('on a good day')", .145, .075, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("Goodfire", .235, .285, "pibbss", uncertainty_x=.020, uncertainty_y=.020),
    Point("Agent discovery — Gunnar", .355, .255, "pibbss", uncertainty_x=.020, uncertainty_y=.020),
    Point("Groundless.ai — Sahil", .53, .235, "pibbss", uncertainty_x=.10, uncertainty_y=.07),
    Point("Brain-like AI", .435, .235, "pibbss", uncertainty_x=.030, uncertainty_y=.030),
    Point("Empowerment + collective direction — Jaime", .515, .265, "pibbss", uncertainty_x=.030, uncertainty_y=.030),
    Point("Evolutionary psychology / moral patienthood / constitutional wisdom — Roger", .72, .195, "pibbss", uncertainty_x=.07, uncertainty_y=.035),
    Point("PrincInt — Dušan Nešić", .655, .135, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("Post-AI institutional arrangements — Alessandro", .715, .165, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("Alignment Attractor", .735, .105, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("AFFINE", .815, .285, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("SJ's taxonomy of agency (if they get a bit too excited)", .895, .065, "pibbss", uncertainty_x=.025, uncertainty_y=.025),
    Point("Vulnerability fanaticism — Yudkowsky fanfiction", .965, .045, "pibbss", uncertainty_x=.020, uncertainty_y=.020),
]

X_LABELS = [
    "Math / logic", "Formal AI theory", "Control / verification",
    "Security / mechanistic ML", "Empirical ML / alignment engineering",
    "HCI / psychology", "Organizational process / economics",
    "Law / institutions", "International relations",
    "Ethics / public deliberation", "Culture / worldview",
]

PIBBSS_LABEL_SCALE = 1.5

Y_LABELS = [
    "Pre-paradigmatic intuition", "Conceptual distinction",
    "Philosophical / theoretical framing", "Toy formalization",
    "Research agenda", "Early prototype", "Model organism / benchmark",
    "Empirical research method", "Methodological stabilization",
    "Engineering prototype", "Translational safety tool",
    "Internal operational process", "Productized evaluation / monitoring",
    "Deployment gate", "Runtime safety control", "Organizational standard",
    "External audit / assurance", "Industry standard",
    "Regulatory / contractual requirement",
    "Infrastructure-level enforcement", "Mature deployment regime",
]


def selected(dataset: str) -> list[Point]:
    if dataset == "interventions":
        return INTERVENTIONS
    if dataset == "pibbss":
        return PIBBSS
    return INTERVENTIONS + PIBBSS


def y_axis_half(y_half: Optional[str]) -> tuple[float, float, list[float], list[str]]:
    if y_half == "bottom":
        return 0.0, 0.5, [i / 20 for i in range(11)], Y_LABELS[:11]
    if y_half == "top":
        return 0.5, 1.0, [i / 20 for i in range(10, 21)], Y_LABELS[10:]
    return 0.0, 1.0, [i / 20 for i in range(21)], Y_LABELS


def repel_labels(
    texts, anchors, scales=None, y_min=0.0, y_max=1.0, iterations=600,
):
    if scales is None:
        scales = [1.0] * len(anchors)
    positions = [
        [x + (0.018 * s if x < .5 else -0.018 * s), y + 0.012 * s]
        for (x, y), s in zip(anchors, scales)
    ]
    y_pad = 0.02 * (y_max - y_min)
    for _ in range(iterations):
        for i in range(len(positions)):
            for j in range(i + 1, len(positions)):
                dx = positions[j][0] - positions[i][0]
                dy = positions[j][1] - positions[i][1]
                sep = max(scales[i], scales[j])
                if abs(dx) < .10 * sep and abs(dy) < .035 * sep:
                    sx = -1 if dx >= 0 else 1
                    sy = -1 if dy >= 0 else 1
                    positions[i][0] += sx * .0015
                    positions[j][0] -= sx * .0015
                    positions[i][1] += sy * .0010
                    positions[j][1] -= sy * .0010
        for i, (ax, ay) in enumerate(anchors):
            positions[i][0] += .01 * (ax - positions[i][0])
            positions[i][1] += .01 * (ay - positions[i][1])
            positions[i][0] = min(.98, max(.02, positions[i][0]))
            positions[i][1] = min(y_max - y_pad, max(y_min + y_pad, positions[i][1]))
    for text, (x, y) in zip(texts, positions):
        text.set_position((x, y))


def render(
    dataset, output, width, height, dpi, label_scale, show_trends, show_uncertainty,
    y_half=None,
):
    points = selected(dataset)
    y_min, y_max, y_ticks, y_labels = y_axis_half(y_half)
    fig, ax = plt.subplots(figsize=(width, height), dpi=dpi)
    ax.set_xlim(0, 1)
    ax.set_ylim(y_min, y_max)
    ax.grid(True, alpha=.18, linewidth=.45)

    colors = {"interventions": "#1f77b4", "pibbss": "#d62728"}
    markers = {"interventions": "o", "pibbss": "s"}

    texts, anchors, scales = [], [], []
    pibbss_zoom = dataset == "pibbss" and y_half is not None
    font_scale = PIBBSS_LABEL_SCALE if pibbss_zoom else 1.0
    for p in points:
        c = colors[p.dataset]
        point_scale = PIBBSS_LABEL_SCALE if p.dataset == "pibbss" and y_half else 1.0
        if show_trends and p.start_x is not None and p.start_y is not None:
            ax.add_patch(FancyArrowPatch(
                (p.start_x, p.start_y), (p.x, p.y),
                arrowstyle="-|>", mutation_scale=9,
                linewidth=1.2, color=c, alpha=.50
            ))
        if show_uncertainty and p.uncertainty_x and p.uncertainty_y:
            ax.errorbar(
                p.x, p.y, xerr=p.uncertainty_x, yerr=p.uncertainty_y,
                fmt="none", ecolor=c, alpha=.28, capsize=2, linewidth=.8
            )
        ax.scatter(p.x, p.y, s=58, marker=markers[p.dataset], color=c, alpha=.92, zorder=3)
        t = ax.text(
            p.x, p.y, p.name, fontsize=7.8 * label_scale * point_scale,
            color=c, ha="left", va="bottom",
            bbox=dict(boxstyle="round,pad=.18", fc="white", ec=c, alpha=.84),
            zorder=4,
        )
        texts.append(t)
        anchors.append((p.x, p.y))
        scales.append(point_scale)

    repel_labels(texts, anchors, scales, y_min=y_min, y_max=y_max)

    ax.set_xticks([i / 10 for i in range(11)])
    ax.set_xticklabels(X_LABELS, rotation=35, ha="right", fontsize=8 * font_scale)
    ax.set_yticks(y_ticks)
    ax.set_yticklabels(y_labels, fontsize=7.2 * font_scale)

    ax.set_xlabel("Academic approach: hard → soft", fontsize=13 * font_scale)
    ax.set_ylabel(
        "Research maturity: pre-paradigmatic → mature deployment",
        fontsize=13 * font_scale,
    )
    ax.set_title(
        {
            "interventions": "AI safety interventions",
            "pibbss": "PIBBSS 2026 projects",
            "both": "AI safety interventions and PIBBSS 2026 projects",
        }[dataset],
        fontsize=17 * font_scale,
        pad=14,
    )

    handles = []
    if dataset in ("interventions", "both"):
        handles.append(Line2D([0], [0], marker="o", linestyle="", color=colors["interventions"], label="Intervention families"))
    if dataset in ("pibbss", "both"):
        handles.append(Line2D([0], [0], marker="s", linestyle="", color=colors["pibbss"], label="PIBBSS projects"))
    ax.legend(handles=handles, loc="upper left", framealpha=.92, fontsize=10 * font_scale)

    fig.tight_layout()
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", choices=["interventions", "pibbss", "both"], default="both")
    parser.add_argument("--output", type=Path, default=Path("ai_safety_map.png"))
    parser.add_argument("--width", type=float, default=18)
    parser.add_argument("--height", type=float, default=13)
    parser.add_argument("--dpi", type=int, default=180)
    parser.add_argument("--label-scale", type=float, default=1.0)
    parser.add_argument("--show-trends", action="store_true")
    parser.add_argument("--show-uncertainty", action="store_true")
    parser.add_argument(
        "--y-half",
        choices=["bottom", "top"],
        default=None,
        help="show only the bottom or top half of the vertical maturity axis",
    )
    args = parser.parse_args()
    render(
        args.dataset, args.output, args.width, args.height, args.dpi,
        args.label_scale, args.show_trends, args.show_uncertainty, args.y_half,
    )
    print(args.output.resolve())


if __name__ == "__main__":
    main()
