"""
main_part_b.py
--------------
 – Simulated Annealing.

Algorithms implemented:
  Part B: Simulated Annealing 
          T0=1000 | alpha=0.95 | T_min=0.01


Runs:
  1. SA experiments across lambda = {1, 10, 50, 100}
  2. Prints summary table
  3. Saves results to results/sa_results.csv

Usage:
    python main_part_b.py
"""

import os
import csv

from problem_generator import generate_problem
from simulated_annealing import run_sa_experiments


LAMBDA_VALUES = [1, 10, 50, 100]
NUM_RUNS      = 10      # independent runs per lambda
SEED          = 42      # (seed)  problem instance
OUTPUT_DIR    = "results"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def save_results_csv(results, algorithm_name, filename):
    """
    Save aggregated experiment results to a CSV file.
    Columns: algorithm, lambda, avg_cost, std_dev, variance,
             avg_hospitals, avg_runtime, best_cost
    """
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "algorithm", "lambda",
            "avg_cost", "std_dev", "variance",
            "avg_hospitals", "avg_runtime", "best_cost"
        ])
        for lam, stats in results.items():
            writer.writerow([
                algorithm_name,
                lam,
                f"{stats['avg_cost']:.4f}",
                f"{stats['std_dev']:.4f}",
                f"{stats['variance']:.4f}",
                f"{stats['avg_hospitals']:.2f}",
                f"{stats['avg_runtime']:.4f}",
                f"{stats['best_cost']:.4f}",
            ])
    print(f"  Results saved → {filepath}")


# Generate the shared problem instance
print("=" * 60)
print("  Hospital Location Optimization")
print("  Simulated Annealing")
print("=" * 60)
print("\nGenerating problem instance (seed=42, n=100, m=100)...")

population, weights, candidates = generate_problem(
    n_population=100, n_candidates=100, seed=SEED
)

print(f"  Population points : {len(population)}")
print(f"  Candidate sites   : {len(candidates)}")
print(f"  Lambda values     : {LAMBDA_VALUES}")
print(f"  Runs per setting  : {NUM_RUNS}")
# run simulated annealing

print("\n" + "=" * 60)
print("  SIMULATED ANNEALING")
print("  T0=1000  |  alpha=0.95  |  T_min=0.01")
print("  Neighbor: single bit-flip (random successor)")
print("=" * 60)

sa_results = run_sa_experiments(
    population, weights, candidates, LAMBDA_VALUES, num_runs=NUM_RUNS
)

save_results_csv(sa_results, "Simulated Annealing", "sa_results.csv")


print("\n" + "=" * 72)
print("  SUMMARY TABLE –(Simulated Annealing Results )")
print("=" * 72)
print(f"  {'Lambda':>8} | {'Avg Cost':>10} | {'Std Dev':>8} | "
      f"{'Avg Hosp':>9} | {'Best Cost':>10} | {'Avg Time(s)':>11}")
print("-" * 72)

for lam in LAMBDA_VALUES:
    sa = sa_results[lam]
    print(f"  {lam:>8} | {sa['avg_cost']:>10.2f} | {sa['std_dev']:>8.2f} | "
          f"{sa['avg_hospitals']:>9.1f} | {sa['best_cost']:>10.2f} | "
          f"{sa['avg_runtime']:>11.3f}")

print("-" * 72)
