import random
import json
import os
import time
from functools import partial
import matplotlib.pyplot as plt

from src.operators import generate_chromosome, onemax_fitness, knapsack_fitness, tournament_selection, one_point_crossover, bitflip_mutation
from src.ga import run_ga

def save_comparison_curves():
    oop_path = "reports/results_oop.json"
    fp_path = "reports/results_fp.json"
    available_results = {}

    if os.path.exists(oop_path):
        with open(oop_path, "r") as f:
            available_results["OOP"] = json.load(f)
    if os.path.exists(fp_path):
        with open(fp_path, "r") as f:
            available_results["FP"] = json.load(f)

    if not available_results:
        return

    for problem in ("onemax", "knapsack"):
        plt.figure()
        for label, results in available_results.items():
            plt.plot(results[problem]["history"], label=label)
        plt.title(f"{problem.capitalize()} Curve")
        plt.xlabel("Generation")
        plt.ylabel("Fitness")
        plt.grid(True)
        plt.legend()
        plt.savefig(f"reports/{problem}_curve.png")
        plt.close()

def main():
    random.seed(42)
    
    pop_size = 100
    chrom_length = 100
    max_gen = 300
    elitism = 2
    
    select_fn = partial(tournament_selection, k=3)
    crossover_fn = partial(one_point_crossover, 0.9)
    mutate_fn = partial(bitflip_mutation, 1/chrom_length)

    start_time = time.time()
    history_om, best_om = run_ga(
        pop_size, chrom_length, max_gen, elitism, 
        onemax_fitness, select_fn, crossover_fn, mutate_fn, generate_chromosome
    )
    time_om = time.time() - start_time
    print(f"OneMax FP - Best Fitness: {best_om[1]}, Time: {time_om:.4f}s")

    random.seed(42)

    items = tuple((random.randint(1, 20), random.randint(10, 100)) for _ in range(100))
    total_weight = sum(w for w, v in items)
    capacity = total_weight * 0.4
    
    bound_knapsack_fitness = partial(knapsack_fitness, items=items, capacity=capacity)
    
    start_time = time.time()
    history_ks, best_ks = run_ga(
        pop_size, chrom_length, max_gen, elitism, 
        bound_knapsack_fitness, select_fn, crossover_fn, mutate_fn, generate_chromosome
    )
    time_ks = time.time() - start_time
    print(f"Knapsack FP - Best Fitness: {best_ks[1]}, Time: {time_ks:.4f}s")

    combined_results = {
        "onemax": {
            "best_fitness": best_om[1],
            "runtime": time_om,
            "history": list(history_om),
        },
        "knapsack": {
            "best_fitness": best_ks[1],
            "runtime": time_ks,
            "history": list(history_ks),
        },
    }
    os.makedirs("reports", exist_ok=True)
    with open("reports/results_fp.json", "w") as f:
        json.dump(combined_results, f, indent=4)
    save_comparison_curves()

if __name__ == "__main__":
    main()