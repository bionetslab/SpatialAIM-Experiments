"""
Every number quoted in Results 2.2 (Overleaf sections/results/02-reconstruction.tex),
printed in the order the text uses them.

Same data and pairing as the figure: best_per_run.csv, SpatialAIM = the better
start (exp1.best_start) at K = "all", compared with the same mapper on the
annotation at K = T (exp1.paired), one comparison per (pair, tree, mapper).

    reconstruction  share ahead / tied / behind, mean Δ over the ten references
                    (per-reference mean first), share within ±0.1   -> panel a
    granularity     share with proposed K below T, median K and T  -> panel a (ΔK)
    linkage         share of (pair, mapper) whose ward and average runs agree
                    within 0.05 cosine
    mappers         each mapper's offset from the five-mapper mean, averaged per
                    reference (panels.centred)                     -> panels b, c
"""

from __future__ import annotations
import logging
from spatialaim_experiments import exp1
from panels import METRIC_GENE, METRIC_SPOT, centred

METRICS = {"per spot": METRIC_SPOT, "per gene": METRIC_GENE}
WITHIN_ANNOTATION = 0.1   # |Δ cosine| SpatialAIM vs annotation counted as "within"
WITHIN_LINKAGE = 0.05     # |ward - average| counted as agreeing


def pct(mask) -> str:
    return f"{100 * mask.mean():.1f} %"


def main() -> None:
    df = exp1.best_start(exp1.load())
    runs = df[df["role"] == "spatialaim"]
    print(f"{df['pair_dir'].nunique()} pairs, {df['reference'].nunique()} references\n")

    print("Reconstruction, SpatialAIM - annotation")
    for label, metric in METRICS.items():
        pr = exp1.paired(df, metric)
        d = pr["delta"]
        per_ref = pr.groupby("reference")["delta"].mean().mean()
        print(f"  {label}: n = {len(pr)}, ahead {pct(d > 0)}, tied {pct(d == 0)}, "
              f"behind {pct(d < 0)}; mean over references {per_ref:+.3f}; "
              f"within +/-{WITHIN_ANNOTATION} {pct(d.abs() <= WITHIN_ANNOTATION)}")

    pr = exp1.paired(df, METRIC_SPOT)
    print("\nGranularity, proposed K against annotated T")
    print(f"  K < T in {pct(pr['k'] < pr['k_base'])}, K = T in {pct(pr['k'] == pr['k_base'])}, "
          f"K > T in {pct(pr['k'] > pr['k_base'])}; "
          f"median K {pr['k'].median():g} against T {pr['k_base'].median():g}; "
          f"mean K {pr['k'].mean():.1f} against T {pr['k_base'].mean():.1f}")
    below = (pr["k"] < pr["k_base"]).groupby(pr["reference"]).mean()
    print(f"  K < T per reference (mean over the ten): {100 * below.mean():.1f} %; "
          + ", ".join(f"{r} {100 * v:.0f} %" for r, v in below.items()))
    ref_med = pr.groupby("reference")[["k", "k_base"]].median()
    print(f"  per reference, median of the ten per-reference medians: K {ref_med['k'].median():g} "
          f"against T {ref_med['k_base'].median():g}; mean of them: K {ref_med['k'].mean():.1f} "
          f"against T {ref_med['k_base'].mean():.1f}")
    print("    " + ", ".join(f"{r} {row.k:g}/{row.k_base:g}" for r, row in ref_med.iterrows()))
    print("  pairs per reference: " + ", ".join(
        f"{r} {n}" for r, n in pr.groupby("reference")["pair_dir"].nunique().items()))

    print("\nLinkage, ward against average on the same pair and mapper")
    for label, metric in METRICS.items():
        wide = runs.pivot_table(index=["pair_dir", "mapper"], columns="tree", values=metric)
        diff = (wide["ward"] - wide["average"]).abs().dropna()
        print(f"  {label}: n = {len(diff)}, within {WITHIN_LINKAGE} in {pct(diff <= WITHIN_LINKAGE)}")

    print("\nMappers, offset from the five-mapper mean (averaged per reference)")
    for label, metric in METRICS.items():
        offset = centred(df, metric).groupby(["reference", "mapper"]).mean()
        by_mapper = offset.groupby("mapper").mean().sort_values(ascending=False)
        print(f"  {label}: " + ", ".join(f"{m} {v:+.3f}" for m, v in by_mapper.items()))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    main()
