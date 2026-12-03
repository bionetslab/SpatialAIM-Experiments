"""
Every number quoted in Results 2.4 (Overleaf sections/results/04-biology-topology.tex),
for one mapper (default nearest centroid, as figure 4), on the average tree.

Same data and pairing as the figure (panels.comparisons): SpatialAIM = the better
start at K = "all", against the same mapper on the annotation at K = T.

    per metric  mean over the ten references of the per-reference means (the
                scatter points, panels.scatter_points), SpatialAIM against the
                annotation; references where SpatialAIM is higher (panel c,
                panels.wins); pairs where each side is above chance (> 0)

    python sections/04_biology/text_numbers.py [--mapper wann]
"""

from __future__ import annotations
import argparse
import logging
from spatialaim_experiments import exp1
from spatialaim_experiments.style import MAPPERS
from panels import METRICS, comparisons, scatter_points, wins

# reported too when best_per_run.csv has them; not in the figure
EXTRA = ["nhood_mean_self_zscore", "local_purity_zscore"]


def main(mapper: str) -> None:
    df = exp1.best_start(exp1.load())
    print(f"mapper {mapper}, average linkage\n")
    for metric in list(METRICS) + [m for m in EXTRA if m in df.columns]:
        pr = comparisons(df, metric, mapper).dropna(subset=[metric, f"{metric}_base"])
        pts = scatter_points(pr, metric)
        won = wins(df, metric).loc[mapper]
        above = (pr[metric] > 0).sum(), (pr[f"{metric}_base"] > 0).sum()
        tag = "" if metric in METRICS else "   [not in figure]"
        print(f"{metric}{tag}\n"
              f"  mean over {len(pts)} references: SpatialAIM {pts['spatialaim'].mean():.3f} "
              f"against annotation {pts['ann'].mean():.3f}\n"
              f"  SpatialAIM higher on {int(won['wins'])}/{int(won['n'])} references\n"
              f"  above chance (> 0): SpatialAIM {above[0]}/{len(pr)} pairs, "
              f"annotation {above[1]}/{len(pr)} pairs")


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mapper", choices=MAPPERS, default="nearest_centroid")
    main(ap.parse_args().mapper)
