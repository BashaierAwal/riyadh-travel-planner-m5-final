"""Plot the verified original V3 baseline; no model requests or revised results."""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "revision/reports/M5_V3_RECHECK.json").read_text())
    if data["records"] != 60:
        raise ValueError("The original complete sixty-run baseline is required")
    metrics = ["APM", "RBM", "HBM", "IFR", "RTC"]
    values = [data["statistics"][key]["conditions"]["baseline"] for key in metrics]
    means = [value["mean"] for value in values]
    deviations = [value["sd_across_seed_means"] for value in values]
    failures = data["failure_counts"]
    if set(failures) != {"repeated_place", "no_output"}:
        raise ValueError("Review changed failure categories before plotting")
    counts = [60 - len(data["failures"]), failures["repeated_place"], failures["no_output"]]
    plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                         "axes.spines.top": False, "axes.spines.right": False})
    fig, (left, right) = plt.subplots(1, 2, figsize=(11.5, 4.8),
                                     gridspec_kw={"width_ratios": [1.45, 1]})
    left.bar(metrics, means, yerr=deviations, capsize=4, width=.64,
             color=["#285777"] * 4 + ["#84939d"], error_kw={"linewidth": 1.3})
    for index, mean in enumerate(means):
        left.text(index, mean + deviations[index] + 2, f"{mean:.2f}", ha="center", fontsize=10)
    left.set(ylim=(0, 109), yticks=[0, 20, 40, 60, 80, 100], ylabel="Score (%)")
    left.set_title("Mean and variation across three seeds", fontsize=12, pad=12)
    left.set_axisbelow(True)
    left.grid(axis="y", alpha=.16)
    labels = ["Structurally valid", "Repeated activities", "No readable plan"]
    right.barh(labels, counts, height=.58, color=["#285777", "#b58b57", "#a96565"])
    for index, count in enumerate(counts):
        right.text(count + 1, index, str(count), va="center")
    right.invert_yaxis()
    right.set(xlim=(0, 60), xticks=[0, 20, 40, 60], xlabel="Saved runs (n = 60)")
    right.set_title("Original structural outcomes", fontsize=12, pad=12)
    right.set_axisbelow(True)
    right.grid(axis="x", alpha=.16)
    fig.suptitle("Original M5 V3 baseline", fontsize=16, fontweight="bold", y=.98)
    fig.text(.03, .025, "Error bars: sample SD of three seed means. RTC measures tool coverage. "
             "Structural pass³: 80% (16/20 cases).", fontsize=9, color="#344550")
    fig.tight_layout(rect=[0, .09, 1, .92])
    destination = root / "reports/figures"
    destination.mkdir(exist_ok=True)
    fig.savefig(destination / "M5_V3_BASELINE.png", dpi=200, facecolor="white")
    fig.savefig(destination / "M5_V3_BASELINE.svg", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
