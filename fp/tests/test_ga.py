import unittest
from functools import partial
from src.operators import onemax_fitness, knapsack_fitness, tournament_selection, one_point_crossover, bitflip_mutation, generate_chromosome
from src.ga import run_ga

class TestFPGeneticAlgorithm(unittest.TestCase):

    def test_onemax_fitness(self):
        chromosome = (1, 1, 0, 0, 1)
        self.assertEqual(onemax_fitness(chromosome), 3)

    def test_knapsack_fitness(self):
        items = ((10, 100), (20, 200))
        capacity = 15
        
        chrom1 = (1, 0)
        self.assertEqual(knapsack_fitness(chrom1, items, capacity), 100)

        chrom2 = (1, 1)
        self.assertEqual(knapsack_fitness(chrom2, items, capacity), 0)

    def test_tournament_selection(self):
        evaluated_pop = (
            ((1, 0, 0), 10),
            ((1, 1, 1), 50),
            ((0, 0, 0), 5)
        )
        
        winner_chrom = tournament_selection(evaluated_pop, k=3)
        self.assertEqual(winner_chrom, (1, 1, 1))

    def test_crossover(self):
        parent1 = (1, 1, 1, 1)
        parent2 = (0, 0, 0, 0)
        
        child1, child2 = one_point_crossover(1.0, parent1, parent2)
        
        self.assertEqual(len(child1), 4)
        self.assertEqual(len(child2), 4)
        self.assertNotEqual(child1, (1, 1, 1, 1))
        self.assertNotEqual(child2, (0, 0, 0, 0))

    def test_mutation(self):
        chromosome = (0, 0, 0, 0)
        mutated = bitflip_mutation(1.0, chromosome)
        self.assertEqual(mutated, (1, 1, 1, 1))

    def test_improvement_over_generations(self):
        
        select_fn = partial(tournament_selection, k=2)
        crossover_fn = partial(one_point_crossover, 0.9)
        mutate_fn = partial(bitflip_mutation, 0.01)
        
        history, best = run_ga(
            pop_size=10, chrom_length=10, max_gen=5, elitism=2,
            fitness_fn=onemax_fitness, select_fn=select_fn, 
            crossover_fn=crossover_fn, mutate_fn=mutate_fn, 
            generate_chrom_fn=generate_chromosome
        )
        
        self.assertGreaterEqual(history[-1], history[0])

if __name__ == '__main__':
    unittest.main()