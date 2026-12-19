"""Reproduce the report's scenario table from results.json using only Python."""
from pathlib import Path
import json
import math


def scenario(results, population):
    """Convert a signed uninsured-rate effect (pp) to a reduction in people."""
    if not isinstance(population, int) or population <= 0:
        raise ValueError("Population must be a positive integer")
    beta, lo, hi, baseline = (float(results[key]) for key in
                             ("estimate", "ci_low", "ci_high", "baseline"))
    if not all(map(math.isfinite, (beta, lo, hi, baseline))) or not lo <= beta <= hi:
        raise ValueError("Check coefficient and confidence limits")
    scale = population / 100
    return {
        "population": population,
        "fewer_uninsured": -beta * scale,
        "lower": -hi * scale,
        "upper": -lo * scale,
        "with_expansion_pct": baseline + beta,
        "rate_ci_pct": (baseline + lo, baseline + hi),
    }


def main():
    path = Path(__file__).with_name("results.json")
    results = json.loads(path.read_text(encoding="utf-8"))
    expected = {1_000_000: (11771, 244, 23298), 2_000_000: (23541, 488, 46595)}
    for population, target in expected.items():
        row = scenario(results, population)
        values = tuple(round(row[key]) for key in ("fewer_uninsured", "lower", "upper"))
        print(f"{population:,} residents: {values[0]:,} fewer uninsured "
              f"(95% CI {values[1]:,} to {values[2]:,})")
        if values != target:
            raise ValueError(f"Scenario differs from the report. Expected {target}, got {values}")
    print("Both scenarios match the report.")


if __name__ == "__main__":
    main()
