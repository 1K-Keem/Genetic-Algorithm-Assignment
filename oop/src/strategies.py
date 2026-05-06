from abc import ABC, abstractmethod
import random

class FitnessStrategy(ABC):
    @abstractmethod
    def calculate(self, chromosome):
        pass

class OneMaxFitness(FitnessStrategy):
    def calculate(self, chromosome):
        return sum(chromosome.genes)

class KnapsackFitness(FitnessStrategy):
    def __init__(self, items, capacity):
        self.items = items
        self.capacity = capacity

    def calculate(self, chromosome):
        total_weight = sum(item['weight'] for i, item in enumerate(self.items) if chromosome.genes[i])
        total_value = sum(item['value'] for i, item in enumerate(self.items) if chromosome.genes[i])
        return total_value if total_weight <= self.capacity else 0

class SelectionStrategy(ABC):
    @abstractmethod
    def select(self, population):
        pass

class TournamentSelection(SelectionStrategy):
    def __init__(self, k=3):
        self.k = k

    def select(self, population):
        tournament = random.sample(population.individuals, self.k)
        return max(tournament, key=lambda ind: ind.fitness)

class CrossoverStrategy(ABC):
    @abstractmethod
    def crossover(self, parent1, parent2):
        pass

class OnePointCrossover(CrossoverStrategy):
    def __init__(self, probability=0.9):
        self.probability = probability

    def crossover(self, parent1, parent2):
        if random.random() < self.probability:
            point = random.randint(1, len(parent1.genes) - 1)
            child1_genes = parent1.genes[:point] + parent2.genes[point:]
            child2_genes = parent2.genes[:point] + parent1.genes[point:]
            return child1_genes, child2_genes
        return parent1.genes.copy(), parent2.genes.copy()

class MutationStrategy(ABC):
    @abstractmethod
    def mutate(self, genes):
        pass

class BitflipMutation(MutationStrategy):
    def __init__(self, probability):
        self.probability = probability

    def mutate(self, genes):
        return [1 - gene if random.random() < self.probability else gene for gene in genes]