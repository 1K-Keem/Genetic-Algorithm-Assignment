import unittest
from src.chromosome import Chromosome
from src.population import Population
from src.ga import GeneticAlgorithm
from src.strategies import OneMaxFitness, KnapsackFitness, TournamentSelection, OnePointCrossover, BitflipMutation

class TestOOPGeneticAlgorithm(unittest.TestCase):

    def test_onemax_fitness(self):
        chrom = Chromosome(genes=[1, 1, 0, 0, 1])
        strategy = OneMaxFitness()
        chrom.evaluate(strategy)
        self.assertEqual(chrom.fitness, 3)

    def test_knapsack_fitness(self):
        items = [{'weight': 10, 'value': 100}, {'weight': 20, 'value': 200}]
        strategy = KnapsackFitness(items, capacity=15)
        
        chrom1 = Chromosome(genes=[1, 0])
        chrom1.evaluate(strategy)
        self.assertEqual(chrom1.fitness, 100)

        chrom2 = Chromosome(genes=[1, 1])
        chrom2.evaluate(strategy)
        self.assertEqual(chrom2.fitness, 0)

    def test_tournament_selection(self):
        pop = Population(size=3, length=5)
        pop.individuals[0].fitness = 10
        pop.individuals[1].fitness = 50
        pop.individuals[2].fitness = 5
        
        strategy = TournamentSelection(k=3)
        winner = strategy.select(pop)
        self.assertEqual(winner.fitness, 50)

    def test_crossover(self):
        parent1 = Chromosome(genes=[1, 1, 1, 1])
        parent2 = Chromosome(genes=[0, 0, 0, 0])
        strategy = OnePointCrossover(probability=1.0)
        
        child1, child2 = strategy.crossover(parent1, parent2)
        
        self.assertEqual(len(child1), 4)
        self.assertEqual(len(child2), 4)
        self.assertNotEqual(child1, [1, 1, 1, 1])
        self.assertNotEqual(child2, [0, 0, 0, 0])

    def test_mutation(self):
        genes = [0, 0, 0, 0]
        strategy = BitflipMutation(probability=1.0)
        mutated = strategy.mutate(genes)
        self.assertEqual(mutated, [1, 1, 1, 1])

    def test_improvement_over_generations(self):

        fitness_strat = OneMaxFitness()
        selection = TournamentSelection(k=2)
        crossover = OnePointCrossover(probability=0.9)
        mutation = BitflipMutation(probability=0.01)
        
        ga = GeneticAlgorithm(
            pop_size=10, chrom_length=10, fitness_strat=fitness_strat,
            selection_strat=selection, crossover_strat=crossover, 
            mutation_strat=mutation, elitism=2, max_gen=5
        )
        
        history, best, _ = ga.run()
        
        self.assertGreaterEqual(history[-1], history[0])

if __name__ == '__main__':
    unittest.main()