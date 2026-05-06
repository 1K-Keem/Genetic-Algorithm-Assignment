from .chromosome import Chromosome

class Population:
    def __init__(self, size, length):
        self.size = size
        self.length = length
        self.individuals = [Chromosome(length=self.length) for _ in range(self.size)]

    def evaluate(self, fitness_strategy):
        for ind in self.individuals:
            ind.evaluate(fitness_strategy)

    def get_best(self, count):
        sorted_individuals = sorted(self.individuals, key=lambda ind: ind.fitness, reverse=True)
        return sorted_individuals[:count]