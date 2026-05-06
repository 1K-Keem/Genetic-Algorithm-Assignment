import random

class Chromosome:
    def __init__(self, length=None, genes=None):
        if genes is not None:
            self.genes = genes
        else:
            self.genes = [random.randint(0, 1) for _ in range(length)]
        self.fitness = 0.0

    def evaluate(self, fitness_strategy):
        self.fitness = fitness_strategy.calculate(self)