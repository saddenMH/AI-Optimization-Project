# AI Optimization Project

An Artificial Intelligence project focused on solving optimization problems using Hill Climbing and Simulated Annealing algorithms, implemented in Python.

## Project Overview

This project explores local search optimization techniques and compares their performance under different configurations.

It includes implementations of Hill Climbing and Simulated Annealing, along with problem generation, visualization, and experimental result analysis.

## Algorithms Used

- **Hill Climbing:** A local search algorithm that improves the current solution by moving toward better neighboring solutions.
- **Simulated Annealing:** A probabilistic optimization algorithm that can accept worse solutions to escape local optima.

## Features

- Generate optimization problems.
- Implement Hill Climbing algorithm.
- Implement Simulated Annealing algorithm.
- Compare different lambda values.
- Visualize cost curves and solution maps.
- Save and analyze experimental results.

## Technologies Used

- Python
- NumPy
- Matplotlib
- Pandas

## Project Structure

```text
AI-Optimization-Project/
│
├── main.py
├── main_part_b.py
├── hill_climbing.py
├── simulated_annealing.py
├── problem_generator.py
├── utils.py
├── visualization.py
├── hill_climbing_results.csv
├── cost_curve_lambda_1.png
├── cost_curve_lambda_100.png
├── lambda_comparison.png
├── map_lambda_1.png
├── map_lambda_100.png
└── ReportProjectAI.docx
```

## How to Run

1. Clone or download the repository.
2. Install the required Python libraries:

```bash
pip install numpy matplotlib pandas
```

3. Run the main Python files:

```bash
python main.py
```

You can also run `main_part_b.py` for the second part of the project.

## Results and Visualization

The project includes visualizations and experimental results to analyze the optimization algorithms and compare their behavior under different configurations.

## Author
**Sadeen Haddad**
