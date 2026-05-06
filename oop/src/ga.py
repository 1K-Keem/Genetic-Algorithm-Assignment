import time
from .population import Population
from .chromosome import Chromosome

class GeneticAlgorithm:
    def __init__(self, pop_size, chrom_length, fitness_strat, selection_strat, crossover_strat, mutation_strat, elitism=2, max_gen=300):
        self.pop_size = pop_size
        self.chrom_length = chrom_length
        self.fitness_strat = fitness_strat
        self.selection_strat = selection_strat
        self.crossover_strat = crossover_strat
        self.mutation_strat = mutation_strat
        self.elitism = elitism
        self.max_gen = max_gen

    def run(self):
        start_time = time.time()
        population = Population(self.pop_size, self.chrom_length)
        population.evaluate(self.fitness_strat)
        
        history = []

        for _ in range(self.max_gen):
            best_current = population.get_best(1)[0]
            history.append(best_current.fitness)

            new_individuals = population.get_best(self.elitism)

            while len(new_individuals) < self.pop_size:
                parent1 = self.selection_strat.select(population)
                parent2 = self.selection_strat.select(population)

                child1_genes, child2_genes = self.crossover_strat.crossover(parent1, parent2)
                
                child1_genes = self.mutation_strat.mutate(child1_genes)
                child2_genes = self.mutation_strat.mutate(child2_genes)

                new_individuals.append(Chromosome(genes=child1_genes))
                if len(new_individuals) < self.pop_size:
                    new_individuals.append(Chromosome(genes=child2_genes))

            population.individuals = new_individuals
            population.evaluate(self.fitness_strat)

        best_overall = population.get_best(1)[0]
        history.append(best_overall.fitness)
        end_time = time.time()
        
        return history, best_overall, end_time - start_time