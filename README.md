# Genetic Algorithm (GA) - OOP vs Functional Programming

This repository contains two parallel implementations of a Genetic Algorithm designed to solve the OneMax and 0/1 Knapsack optimization problems. The project demonstrates the architectural trade-offs between Object-Oriented Programming (OOP) and Functional Programming (FP) paradigms.

## Student Information
* **Name:** Trần Văn Thiên Kim
* **Student ID:** 2411816

## Execution Instructions

### Prerequisites
Ensure you have Python 3 installed along with the `matplotlib` library for generating the fitness curve plots.
```bash
pip install matplotlib
```

## Running the Algorithms
Run the following commands from the root directory (ga-assignment/):

### To run the Object-Oriented Implementation:
```bash
python oop/run.py
```
### To run the Functional Programming Implementation:
```bash
python fp/run.py
```
Both scripts will automatically execute the GA for both the OneMax and Knapsack problems. The terminal will output the best fitness and runtime, while the JSON data and plotted graphs will be generated and saved in the reports/ directory.

Generated report files:
- `onemax_curve.png`
- `knapsack_curve.png`
- `results_oop.json`
- `results_fp.json`

### Running the Test
To verify the logical correctness of the genetic operators, run the test suites by navigating into the respective paradigm directories:
```bash
cd oop
python -m unittest tests.test_ga
```
```bash
cd fp
python -m unittest tests.test_ga
```
## Architectural Design

### OOP Design
The Object-Oriented implementation models the simulation by treating the biological components as stateful entities.

- Encapsulation: The `Chromosome` and `Population` classes act as state managers. A `Chromosome` encapsulates its genetic sequence and internal fitness score, while the `Population` manages sorting and retrieving elites.

- Abstraction & Modularity: The core logic utilizes the Strategy Design Pattern. Instead of hardcoding the evolutionary rules, abstract base classes (`SelectionStrategy`, `CrossoverStrategy`, `FitnessStrategy`) are defined. This allows the main GeneticAlgorithm engine to remain completely decoupled from the specific problem it is solving, making it trivial to swap between OneMax and Knapsack environments.

### FP Design
The Functional Programming implementation discards objects and mutable state entirely in favor of data pipelines.

- Immutability: Genetic sequences and populations are modeled using native Python tuples. Once a generation is created, its memory state is never altered; it is strictly transformed into a new state.

- Purity & Composition: All genetic operators (`bitflip_mutation`, `one_point_crossover`) are pure functions without side effects.

- Higher-Order Functions: The procedural `while` loop is replaced by `functools.reduce`, which threads the population state cleanly through 300 generations. Configuration parameters (like crossover probabilities and Knapsack item capacities) are injected into the pure functions using `functools.partial` (currying) before being mapped over the population.

## Paradigm Reflection
In implementing the Genetic Algorithm using both Object-Oriented (OOP) and Functional Programming (FP) paradigms, the most striking differences lie in state management, control flow, and execution sequence.

The OOP approach is highly intuitive for simulating biological processes. By encapsulating data and behavior within objects, the code maps cleanly to the real-world concepts it models. The implementation of the Strategy pattern further enhances this by providing modularity, allowing operators to be swapped without modifying the core engine. However, imperative loops require careful oversight of mutable state. For example, manual if statements were necessary to catch and discard overflow children to strictly enforce the population size limit during the generational loop.

Conversely, the FP implementation enforces strict immutability. By relying entirely on tuples and pure functions, this paradigm eliminates the risk of unintended side effects: data is transformed rather than modified in-place. The declarative syntax replaces traditional loops with higher-order functions like map and reduce, treating the evolutionary process as a continuous, mathematically rigid data pipeline. While this leads to highly predictable code, it demands a significant shift in computational thinking; instead of relying on loop conditions to check population size, the exact batch size of parent pairs must be pre-calculated using ceiling division to ensure the pipeline neither overflows nor falls short.

Interestingly, while both implementations share identical configurations and starting seeds, their outputs diverge almost immediately. This highlights a fundamental difference in control flow: the OOP version processes individuals sequentially (drawing random numbers per crossover and mutation cycle), whereas the FP version processes data in batches (mapping random generation across entire populations at once). Because the sequence in which the random number generator is called shifts, they explore the genetic search space differently.

Ultimately, OOP offers superior conceptual mapping for real-world simulations, whereas FP provides unmatched data safety and mathematical elegance. Both paradigms successfully converge on optimal solutions, proving that structural philosophy dictates the path, but not the destination.