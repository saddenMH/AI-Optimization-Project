"""
hill_climbing.py
----------------
Hill Climbing algorithm for optimizing hospital placement.

Strategy:
  - Random initialization (~10-20% of candidates selected)
  - Neighbor: toggle one candidate (add or remove a hospital)
  - First-improvement: accept the first neighbor that is better
  - Stop after 500 iterations
  - Multiple restarts to measure stability
"""

import random
from utils import cost_function, count_hospitals


# ─────────────────────────────────────────────
# Initialization
# ─────────────────────────────────────────────

def random_solution(n_candidates, init_ratio=0.15):
    """
    Create a random initial solution.
    Each candidate is selected with probability init_ratio (~15% by default).
    Ensures at least 1 hospital is selected.

    Returns a list of 0s and 1s (length = n_candidates).
    """
    while True:
        solution = [1 if random.random() < init_ratio else 0
                    for _ in range(n_candidates)]
        if sum(solution) > 0:
            return solution


# ─────────────────────────────────────────────
# Neighbor Generation
# ─────────────────────────────────────────────

def get_neighbors(solution):
    """
    Generate all neighbors by toggling one bit at a time.
    Each neighbor either adds or removes one hospital.

    Returns a list of neighbor solutions.
    """
    neighbors = []
    for i in range(len(solution)):
        neighbor = solution[:]          # copy current solution
        neighbor[i] = 1 - neighbor[i]  # toggle: 0 → 1 or 1 → 0
        neighbors.append(neighbor)
    return neighbors


# ─────────────────────────────────────────────
# Hill Climbing (First-Improvement)
# ─────────────────────────────────────────────

def hill_climbing(population, weights, candidates, lam,
                  max_iterations=500, init_ratio=0.15):
    """
    Run one Hill Climbing search from a random starting point.

    Parameters:
        population     : list of (x, y) population points
        weights        : list of weights per population point
        candidates     : list of (x, y) candidate hospital locations
        lam            : hospital cost parameter (lambda)
        max_iterations : maximum number of iterations (default 500)
        init_ratio     : fraction of candidates to select initially

    Returns:
        best_solution  : best solution found (list of 0s and 1s)
        best_cost      : cost of the best solution
        cost_history   : list of costs at each iteration (for plotting)
    """
    n = len(candidates)

    # Step 1: Random initialization
    current_solution = random_solution(n, init_ratio)
    current_cost = cost_function(current_solution, population, weights, candidates, lam)

    cost_history = [current_cost]

    # Step 2: Iterative improvement
    for iteration in range(max_iterations):

        # Generate all neighbors (toggle each candidate one at a time)
        neighbors = get_neighbors(current_solution)

        # Shuffle to get random ordering (first-improvement)
        random.shuffle(neighbors)

        improved = False
        for neighbor in neighbors:
            neighbor_cost = cost_function(neighbor, population, weights, candidates, lam)

            # Accept this neighbor if it's better
            if neighbor_cost < current_cost:
                current_solution = neighbor
                current_cost = neighbor_cost
                improved = True
                break  # First improvement: stop after first better neighbor

        cost_history.append(current_cost)

        # If no improvement found in any neighbor, we're at a local optimum
        if not improved:
            break

    return current_solution, current_cost, cost_history


# ─────────────────────────────────────────────
# Multiple Restarts
# ─────────────────────────────────────────────

def hill_climbing_with_restarts(population, weights, candidates, lam,
                                n_restarts=10, max_iterations=500, init_ratio=0.15):
    """
    Run Hill Climbing multiple times from different random starts.
    This helps assess stability and avoid bad local optima.

    Parameters:
        n_restarts : how many independent runs to do

    Returns:
        best_solution    : best solution found across all restarts
        best_cost        : cost of the best solution
        best_cost_history: cost history of the best run
        all_final_costs  : list of final costs from each restart (for variance)
    """
    best_solution = None
    best_cost = float('inf')
    best_cost_history = []
    all_final_costs = []

    for run in range(n_restarts):
        solution, cost, history = hill_climbing(
            population, weights, candidates, lam,
            max_iterations=max_iterations,
            init_ratio=init_ratio
        )

        all_final_costs.append(cost)

        if cost < best_cost:
            best_cost = cost
            best_solution = solution
            best_cost_history = history

        print(f"  Restart {run + 1}/{n_restarts}: cost = {cost:.2f}, "
              f"hospitals = {count_hospitals(solution)}")

    return best_solution, best_cost, best_cost_history, all_final_costs
