import random
import json
import os
import matplotlib.pyplot as plt
from src.ga import GeneticAlgorithm
from src.strategies import OneMaxFitness, KnapsackFitness, TournamentSelection, OnePointCrossover, BitflipMutation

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
    
    selection = TournamentSelection(k=3)
    crossover = OnePointCrossover(probability=0.9)
    mutation = BitflipMutation(probability=1/chrom_length)

    onemax_fitness = OneMaxFitness()
    ga_onemax = GeneticAlgorithm(
        pop_size, chrom_length, onemax_fitness, 
        selection, crossover, mutation, elitism, max_gen
    )
    history_om, best_om, time_om = ga_onemax.run()
    print(f"OneMax OOP - Best Fitness: {best_om.fitness}, Time: {time_om:.4f}s")

    random.seed(42)
    items = [{'weight': random.randint(1, 20), 'value': random.randint(10, 100)} for _ in range(100)]
    total_weight = sum(item['weight'] for item in items)
    capacity = total_weight * 0.4
    
    knapsack_fitness = KnapsackFitness(items, capacity)
    ga_knapsack = GeneticAlgorithm(
        pop_size, chrom_length, knapsack_fitness, 
        selection, crossover, mutation, elitism, max_gen
    )
    history_ks, best_ks, time_ks = ga_knapsack.run()
    print(f"Knapsack OOP - Best Fitness: {best_ks.fitness}, Time: {time_ks:.4f}s")

    combined_results = {
        "onemax": {
            "best_fitness": best_om.fitness,
            "runtime": time_om,
            "history": history_om,
        },
        "knapsack": {
            "best_fitness": best_ks.fitness,
            "runtime": time_ks,
            "history": history_ks,
        },
    }
    os.makedirs("reports", exist_ok=True)
    with open("reports/results_oop.json", "w") as f:
        json.dump(combined_results, f, indent=4)
    save_comparison_curves()

if __name__ == "__main__":
    main()