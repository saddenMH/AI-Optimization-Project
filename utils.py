"""
utils.py
--------
Shared utility functions for the hospital location optimization project.
Includes: Euclidean distance, nearest hospital finder, cost function.
"""

import math
import random



# Distance & Assignment


def euclidean_distance(point1, point2):
    """Return the Euclidean distance between two (x, y) points."""
    return math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)


def find_nearest_hospital(person, hospitals):
    """
    Given a person's location and a list of hospital locations,
    return the distance to the closest hospital.
    """
    min_dist = float('inf')
    for h in hospitals:
        d = euclidean_distance(person, h)
        if d < min_dist:
            min_dist = d
    return min_dist


# Objective / Cost Function


def cost_function(solution, population, weights, candidates, lam):
    """
    Compute the total cost for a given solution.

    f(H) = sum(w_i * dist(p_i, nearest hospital)) + lambda * |H|

    Parameters:
        solution   : list of 0s and 1s (1 = build hospital at that candidate)
        population : list of (x, y) population points
        weights    : list of weights (number of people at each point)
        candidates : list of (x, y) candidate hospital locations
        lam        : hospital cost parameter (lambda)

    Returns:
        Total cost (float). Returns infinity if no hospitals are selected.
    """
    # Get which candidates are selected
    hospitals = [candidates[i] for i in range(len(solution)) if solution[i] == 1]

    # If no hospitals selected, cost is infinite (invalid solution)
    if len(hospitals) == 0:
        return float('inf')

    # Travel cost: sum of weighted distances to nearest hospital
    travel_cost = 0
    for i in range(len(population)):
        dist = find_nearest_hospital(population[i], hospitals)
        travel_cost += weights[i] * dist

    # Building cost: number of hospitals * lambda
    building_cost = lam * len(hospitals)

    return travel_cost + building_cost

# Solution Helpers


def count_hospitals(solution):
    """Return how many hospitals are selected in a solution."""
    return sum(solution)


def get_hospital_locations(solution, candidates):
    """Return the (x, y) coordinates of selected hospitals."""
    return [candidates[i] for i in range(len(solution)) if solution[i] == 1]
