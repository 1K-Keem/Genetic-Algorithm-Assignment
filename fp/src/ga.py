from functools import reduce
from .operators import evaluate_population

def next_generation(evaluated_pop, pop_size, elitism, select_fn, crossover_fn, mutate_fn, fitness_fn):
    sorted_pop = sorted(evaluated_pop, key=lambda x: x[1], reverse=True)
    elites = tuple(chrom for chrom, fit in sorted_pop[:elitism])
    num_pairs = (pop_size - elitism + 1) // 2   
    parents = tuple((select_fn(evaluated_pop), select_fn(evaluated_pop)) for _ in range(num_pairs))
    children_nested = tuple(crossover_fn(p1, p2) for p1, p2 in parents)
    children_flat = tuple(child for pair in children_nested for child in pair)
    mutated_children = tuple(mutate_fn(c) for c in children_flat)[:pop_size - elitism]
    new_population = elites + mutated_children
    return evaluate_population(new_population, fitness_fn)

def run_ga(pop_size, chrom_length, max_gen, elitism, fitness_fn, select_fn, crossover_fn, mutate_fn, generate_chrom_fn):
    initial_pop = tuple(generate_chrom_fn(chrom_length) for _ in range(pop_size))
    initial_evaluated = evaluate_population(initial_pop, fitness_fn)

    def generation_step(acc, _):
        current_pop, history = acc
        best_fitness = max(current_pop, key=lambda x: x[1])[1]
        new_history = history + (best_fitness,)
        new_pop = next_generation(current_pop, pop_size, elitism, select_fn, crossover_fn, mutate_fn, fitness_fn)
        return (new_pop, new_history)

    final_pop, history = reduce(generation_step, range(max_gen), (initial_evaluated, ()))
    
    best_overall = max(final_pop, key=lambda x: x[1])
    final_history = history + (best_overall[1],)
    
    return final_history, best_overall