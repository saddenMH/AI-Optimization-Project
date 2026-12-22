"""
Simulated Annealing for Hospital Location Optimization

Solution format (Binary Encoding):
  A list of 0s and 1s of length m (number of candidate sites).
  1 = build hospital at that candidate location
  0 = do NOT build

Objective (minimize):
  f(H) = sum_i [ w_i * dist(p_i, nearest hospital) ] + lambda * |H|

Algorithm matches the pseudocode from :
  - Picks a RANDOM successor (not the best) each iteration
  - Accepts better solutions always (delta < 0  for minimization)
  - Accepts worse solutions with probability e^(-delta / T)
    (equivalent to e^(ΔE/T) in the slide's maximization framing)
  - Temperature T is decreased each step via geometric cooling: T ← T * alpha

SA key property :
  "Will find the global optimum if the temperature is lowered slowly enough"
  → alpha close to 1 (e.g. 0.95) achieves slow cooling.
"""

import math
import time
import random

from utils import cost_function, count_hospitals


#  Initialization #                         

def random_solution_sa(n_candidates, init_ratio=0.15):
    """
    Create a random binary solution (list of 0s and 1s).
    Each candidate selected with probability init_ratio (~15% default).
    Guarantees at least one hospital is selected.

    Corresponds to "Select (random) initial state".
    """
    while True:
        solution = [1 if random.random() < init_ratio else 0
                    for _ in range(n_candidates)]
        if sum(solution) > 0:
            return solution

#  Neighbor generation #

def get_neighbor_sa(solution):
    """
    Generate a neighbor by toggling (flipping) one randomly chosen bit.
    Returns a new solution list; does not modify the original.

    "next ← a randomly selected successor of current"
    One-bit flip is the natural neighborhood for binary solutions.
    """
    neighbor = solution[:]
    idx = random.randint(0, len(solution) - 1)
    neighbor[idx] = 1 - neighbor[idx]   # flip: 0→1 or 1→0
    return neighbor

#  simulated annealing#

def simulated_annealing(population, weights, candidates, lam,
                        T0=1000.0, alpha=0.95, T_min=0.01,
                        seed=None):
    """

      current ← MAKE-NODE(INITIAL-STATE[problem])
      for t ← 1 to ∞ do
          T ← schedule[t]                        # here: T *= alpha each step
          if T = 0 then return current           # here: stop when T < T_min
          next ← randomly selected successor of current
          ΔE ← VALUE[next] − VALUE[current]
          if ΔE > 0 then current ← next          # maximization ;
          else current ← next with prob e^(ΔE/T) # for MINIMIZATION we use:
                                                  #   delta = cost(next)-cost(current)
                                                  #   accept if delta < 0 (better)
                                                  #   else accept with e^(-delta/T)
                                                  # mathematically identical.

    Additional improvement over basic pseudocode:
      - Tracks global best solution seen across ALL temperatures
        (not just the final current state), so cooling never loses the best.

    Parameters
    ----------
    population  : list of (x, y)   – population point coordinates
    weights     : list of int/float – number of people at each point
    candidates  : list of (x, y)   – candidate hospital locations
    lam         : float            – hospital construction cost weight (lambda)
    T0          : float            – initial temperature  (default 1000)
    alpha       : float            – cooling rate, 0 < alpha < 1 (default 0.95)
                                     controls how slowly temperature decreases
    T_min       : float            – stop when temperature falls below this value
    seed        : int or None      – random seed for reproducibility

    Returns
    -------
    dict with keys:
        'solution'      : list of 0s and 1s (best solution found)
        'cost'          : best objective value found
        'num_hospitals' : number of hospitals in best solution
        'runtime'       : wall-clock seconds
        'cost_history'  : list of current solution cost at each iteration
    """
    if seed is not None:
        random.seed(seed)

    m = len(candidates)

    
    # Initialization: random starting state (~10–20% hospitals selected)  #
    # "Select (random) initial state"  #

    init_ratio = random.uniform(0.10, 0.20)
    current_solution = random_solution_sa(m, init_ratio)
    current_cost = cost_function(current_solution, population, weights, candidates, lam)
    best_solution = current_solution[:]
    best_cost = current_cost

    cost_history = [current_cost]   # record cost at each step (starts with t=0)
    T = T0
    start_time = time.time()
    # Main SA loop  #
    # "for t ← 1 to ∞ do" — here we loop until T drops below T_min      #
    # (equivalent to T = 0 : the schedule reaches 0 / stops) #

    while T > T_min:

        # "next ← a randomly selected successor of current"
        neighbor = get_neighbor_sa(current_solution)

        # Ensure at least one hospital always remains (domain constraint)
        if sum(neighbor) == 0:
            neighbor[random.randint(0, m - 1)] = 1

        neighbor_cost = cost_function(neighbor, population, weights, candidates, lam)

        # "ΔE ← VALUE[next] − VALUE[current]"
        # (For minimization: delta = cost_neighbor − cost_current)
        delta = neighbor_cost - current_cost

        # "if ΔE > 0 then current ← next"  (we minimize)
        # → equivalent: if delta < 0, the neighbor is better → always accept
        if delta < 0:
            current_solution = neighbor
            current_cost = neighbor_cost
        else:
            # "else current ← next with probability e^(ΔE/T)"
            # For minimization: e^(-delta/T)  [same formula, signs match]
            if random.random() < math.exp(-delta / T):
                current_solution = neighbor
                current_cost = neighbor_cost

        # Update global best 
        if current_cost < best_cost:
            best_solution = current_solution[:]
            best_cost = current_cost

        cost_history.append(current_cost)

        # Geometric cooling: T ← T * alpha  
        T *= alpha

    runtime = time.time() - start_time

    return {
        "solution"      : best_solution,
        "cost"          : best_cost,
        "num_hospitals" : count_hospitals(best_solution),
        "runtime"       : runtime,
        "cost_history"  : cost_history,
    }


def run_sa_experiments(population, weights, candidates, lambdas, num_runs=10):
    """
    Run SA for each lambda value across multiple independent runs.
    Records final cost, runtime, number of hospitals, and variance.

    Parameters
    ----------
    population  : list of (x, y)
    weights     : list of int/float
    candidates  : list of (x, y)
    lambdas     : list of lambda values to test
    num_runs    : independent runs per lambda (for stability/variance measurement)

    Returns
    -------
    dict  {lambda_value -> aggregated stats + per-run data}
    """
    results = {}

    for lam in lambdas:
        print(f"\n  --- Simulated Annealing | lambda = {lam} ---")
        run_results = []

        for run in range(num_runs):
            result = simulated_annealing(
                population, weights, candidates, lam,
                T0=1000.0,   # initial temperature
                alpha=0.95,  # cooling rate 
                T_min=0.01,  # stop condition
                seed=run,
            )
            run_results.append(result)
            print(f"    Run {run + 1:2d}: cost={result['cost']:.2f}, "
                  f"hospitals={result['num_hospitals']}, "
                  f"time={result['runtime']:.3f}s")

        costs       = [r["cost"]          for r in run_results]
        avg_cost    = sum(costs) / len(costs)
        variance    = sum((c - avg_cost) ** 2 for c in costs) / len(costs)
        std_dev     = math.sqrt(variance)
        avg_hosp    = sum(r["num_hospitals"] for r in run_results) / len(run_results)
        avg_runtime = sum(r["runtime"]       for r in run_results) / len(run_results)

        print(f"  --> Avg cost={avg_cost:.2f}, Std dev={std_dev:.2f}, "
              f"Avg hospitals={avg_hosp:.1f}, Avg runtime={avg_runtime:.3f}s")

        results[lam] = {
            "runs"         : run_results,
            "avg_cost"     : avg_cost,
            "variance"     : variance,
            "std_dev"      : std_dev,
            "avg_hospitals": avg_hosp,
            "avg_runtime"  : avg_runtime,
            "best_cost"    : min(costs),
            "best_run"     : run_results[costs.index(min(costs))],
        }

    return results
