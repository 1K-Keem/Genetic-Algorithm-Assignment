# Genetic Algorithm Test Suite

This directory contains the unit tests for the Genetic Algorithm implementation. The tests are built using Python's standard `unittest` framework to verify the correctness of individual genetic operators and the overall evolutionary loop.

## Test Coverage

The test suite strictly covers the requirements specified in the assignment document:

1. **Fitness Evaluation**
   - **OneMax:** Verifies the correct summation of active genes.
   - **Knapsack:** Verifies value summation and the strict enforcement of the capacity constraint (returning 0 if exceeded).

2. **Selection**
   - **Tournament:** Ensures the selection logic correctly identifies and returns the individual with the highest fitness from a randomized sample pool.

3. **Crossover**
   - **One-Point:** Verifies the operator correctly splits and swaps genetic sequences between two parents to yield two distinct offspring of the exact same length.

4. **Mutation**
   - **Bitflip:** Confirms the operator successfully inverts bits when the probability condition is triggered.

5. **Improvement Over Generations**
   - Runs a scaled-down version of the algorithm (small population, few generations).
   - Verifies the integration of the generational loop and ensures the elitism mechanism prevents the maximum fitness from degrading over time.

## Execution Instructions

To execute the test suite without import path errors, you must run the module from the parent directory (`oop/` or `fp/`).

Execute the following command:
```bash  
python -m unittest tests.test_ga