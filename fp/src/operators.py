import random

def generate_chromosome(length):
    """Returns an immutable tuple representing a chromosome."""
    return tuple(random.randint(0, 1) for _ in range(length))

def onemax_fitness(chromosome):
    return sum(chromosome)

def knapsack_fitness(chromosome, items, capacity):
    total_weight = sum(w for bit, (w, v) in zip(chromosome, items) if bit)
    total_value = sum(v for bit, (w, v) in zip(chromosome, items) if bit)
    return total_value if total_weight <= capacity else 0

def evaluate_population(population, fitness_func):
    """Maps a fitness function over the population. Returns tuples of (chromosome, fitness)."""
    return tuple((chrom, fitness_func(chrom)) for chrom in population)

def tournament_selection(evaluated_population, k):
    tournament = random.sample(evaluated_population, k)
    return max(tournament, key=lambda ind: ind[1])[0]

def one_point_crossover(probability, parent1, parent2):
    if random.random() < probability:
        point = random.randint(1, len(parent1) - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
        return child1, child2
    return parent1, parent2

def bitflip_mutation(probability, chromosome):
    return tuple(1 - bit if random.random() < probability else bit for bit in chromosome)