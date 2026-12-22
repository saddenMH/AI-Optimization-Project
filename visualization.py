"""
visualization.py
----------------
All plotting functions for the Hill Climbing experiments.
  1. Cost vs. iteration curve
  2. Final hospital placements on a 2D map
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os


def plot_cost_curve(cost_history, lam, run_label="", save_path=None):
    """
    Plot how cost decreases over iterations during Hill Climbing.

    Parameters:
        cost_history : list of costs at each iteration
        lam          : lambda value used (shown in title)
        run_label    : optional label (e.g. "Best Run")
        save_path    : if given, save the figure to this file path
    """
    plt.figure(figsize=(8, 5))
    plt.plot(cost_history, color='steelblue', linewidth=2)
    plt.xlabel("Iteration", fontsize=12)
    plt.ylabel("Cost", fontsize=12)
    plt.title(f"Hill Climbing – Cost vs. Iteration  (λ = {lam}){' – ' + run_label if run_label else ''}",
              fontsize=13)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"  Saved: {save_path}")
    plt.close()


def plot_hospital_map(population, weights, candidates, solution, lam, save_path=None):
    """
    Plot the 2D map showing:
      - Population points (size scaled by weight)
      - All candidate locations (grey x marks)
      - Selected hospital locations (red stars)

    Parameters:
        population : list of (x, y) population points
        weights    : list of weights per population point
        candidates : list of (x, y) candidate hospital locations
        solution   : list of 0s and 1s (1 = hospital built)
        lam        : lambda value (shown in title)
        save_path  : if given, save the figure to this file path
    """
    fig, ax = plt.subplots(figsize=(8, 8))

    # --- Population points (blue circles, size = weight) ---
    pop_x = [p[0] for p in population]
    pop_y = [p[1] for p in population]
    sizes = [w * 10 for w in weights]   # scale weight → marker size
    ax.scatter(pop_x, pop_y, s=sizes, color='cornflowerblue',
               alpha=0.6, label='Population', zorder=2)

    # --- All candidate locations (grey x marks) ---
    cand_x = [c[0] for c in candidates]
    cand_y = [c[1] for c in candidates]
    ax.scatter(cand_x, cand_y, s=30, color='lightgrey',
               marker='x', label='Candidates (not chosen)', zorder=1)

    # --- Selected hospital locations (red stars) ---
    selected_hospitals = [candidates[i] for i in range(len(solution)) if solution[i] == 1]
    if selected_hospitals:
        hosp_x = [h[0] for h in selected_hospitals]
        hosp_y = [h[1] for h in selected_hospitals]
        ax.scatter(hosp_x, hosp_y, s=200, color='red',
                   marker='*', label=f'Hospitals ({len(selected_hospitals)} built)', zorder=3)

    ax.set_xlim(-2, 102)
    ax.set_ylim(-2, 102)
    ax.set_xlabel("X Coordinate", fontsize=12)
    ax.set_ylabel("Y Coordinate", fontsize=12)
    ax.set_title(f"Hospital Placement Map  (λ = {lam}, {len(selected_hospitals)} hospitals)",
                 fontsize=13)
    ax.legend(fontsize=10)
    ax.grid(True, linestyle='--', alpha=0.3)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"  Saved: {save_path}")
    plt.close()


def plot_lambda_comparison(lambda_values, avg_costs, n_hospitals_list, save_path=None):
    """
    Summary plot: how lambda affects final cost and number of hospitals.

    Parameters:
        lambda_values   : list of lambda values tested
        avg_costs       : average final cost for each lambda
        n_hospitals_list: number of hospitals chosen for each lambda
        save_path       : if given, save the figure to this file path
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Left: Cost vs Lambda
    ax1.plot(lambda_values, avg_costs, marker='o', color='steelblue', linewidth=2)
    ax1.set_xlabel("Lambda (λ)", fontsize=12)
    ax1.set_ylabel("Average Final Cost", fontsize=12)
    ax1.set_title("Effect of λ on Final Cost", fontsize=13)
    ax1.set_xscale('log')
    ax1.grid(True, linestyle='--', alpha=0.5)

    # Right: Number of Hospitals vs Lambda
    ax2.plot(lambda_values, n_hospitals_list, marker='s', color='tomato', linewidth=2)
    ax2.set_xlabel("Lambda (λ)", fontsize=12)
    ax2.set_ylabel("Number of Hospitals", fontsize=12)
    ax2.set_title("Effect of λ on Number of Hospitals", fontsize=13)
    ax2.set_xscale('log')
    ax2.grid(True, linestyle='--', alpha=0.5)

    plt.suptitle("Lambda Parameter Analysis – Hill Climbing", fontsize=14, y=1.02)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"  Saved: {save_path}")
    plt.close()
