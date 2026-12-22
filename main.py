"""
main.py
-------
Entry point for the Hospital Location Optimization project.
Partner A: Hill Climbing + Project Foundation

Runs:
  1. Experiments across lambda = {1, 10, 50, 100}
  2. Saves results to CSV
  3. Generates all plots (cost curves + placement maps + lambda comparison)
"""

import os
from experiments import run_experiments
from visualization import plot_cost_curve, plot_hospital_map, plot_lambda_comparison

# ─────────────────────────────────────────────
# Settings
# ─────────────────────────────────────────────

LAMBDA_VALUES = [1, 10, 50, 100]
N_RESTARTS    = 10        # number of hill climbing restarts per lambda
SEED          = 42        # random seed for reproducibility
OUTPUT_DIR    = "results" # folder where CSV + figures will be saved


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    print("=" * 55)
    print("  Hospital Location Optimization – Hill Climbing")
    print("=" * 55)

    # Step 1: Run all experiments
    results = run_experiments(
        lambda_values=LAMBDA_VALUES,
        n_restarts=N_RESTARTS,
        seed=SEED,
        output_dir=OUTPUT_DIR
    )

    # Step 2: Generate plots for each lambda
    print("\nGenerating plots...")
    for r in results:
        lam = r["lambda"]

        # Plot A: Cost vs Iteration curve
        plot_cost_curve(
            cost_history=r["cost_history"],
            lam=lam,
            run_label="Best Run",
            save_path=os.path.join(OUTPUT_DIR, f"cost_curve_lambda_{lam}.png")
        )

        # Plot B: 2D hospital placement map
        plot_hospital_map(
            population=r["population"],
            weights=r["weights"],
            candidates=r["candidates"],
            solution=r["best_solution"],
            lam=lam,
            save_path=os.path.join(OUTPUT_DIR, f"map_lambda_{lam}.png")
        )

    # Step 3: Lambda comparison summary plot
    avg_costs     = [r["avg_cost"]    for r in results]
    n_hosp_list   = [r["n_hospitals"] for r in results]

    plot_lambda_comparison(
        lambda_values=LAMBDA_VALUES,
        avg_costs=avg_costs,
        n_hospitals_list=n_hosp_list,
        save_path=os.path.join(OUTPUT_DIR, "lambda_comparison.png")
    )

    # Step 4: Print final summary table
    print("\n" + "=" * 55)
    print(f"  {'Lambda':>8} | {'Best Cost':>10} | {'Hospitals':>9} | {'Std Dev':>8} | {'Time(s)':>7}")
    print("-" * 55)
    for r in results:
        print(f"  {r['lambda']:>8} | {r['best_cost']:>10.2f} | {r['n_hospitals']:>9} | "
              f"{r['std_dev']:>8.2f} | {r['runtime_sec']:>7.2f}")
    print("=" * 55)
    print(f"\nAll results saved in: ./{OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
