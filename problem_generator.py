"""
problem_generator.py
--------------------
Generates random instances of the hospital location problem.
Produces population points, weights, and candidate hospital locations.
"""

import random


def generate_problem(n_population=100, n_candidates=100, seed=None):
    """
    Generate a random hospital placement problem instance.

    Parameters:
        n_population : number of population points (default 100)
        n_candidates : number of candidate hospital locations (default 100)
        seed         : random seed for reproducibility (optional)

    Returns:
        population : list of (x, y) tuples in [0, 100] x [0, 100]
        weights    : list of integers in [1, 10] (one per population point)
        candidates : list of (x, y) tuples in [0, 100] x [0, 100]
    """
    if seed is not None:
        random.seed(seed)

    # Generate population points: random (x, y) in [0, 100]
    population = [(round(random.uniform(0, 100), 2),
                   round(random.uniform(0, 100), 2))
                  for _ in range(n_population)]

    # Generate weights: random integers in [1, 10]
    weights = [random.randint(1, 10) for _ in range(n_population)]

    # Generate candidate hospital locations: random (x, y) in [0, 100]
    candidates = [(round(random.uniform(0, 100), 2),
                   round(random.uniform(0, 100), 2))
                  for _ in range(n_candidates)]

    return population, weights, candidates


if __name__ == "__main__":
    # Quick test
    pop, w, cand = generate_problem(seed=42)
    print(f"Population points: {len(pop)}")
    print(f"Weights range: min={min(w)}, max={max(w)}")
    print(f"Candidate locations: {len(cand)}")
    print(f"First population point: {pop[0]}, weight: {w[0]}")
