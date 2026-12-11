
import random

# Dataset: [temperature, occupants, appliance usage]
X = [
    [25, 2, 3],
    [30, 4, 5],
    [22, 1, 2],
    [35, 5, 7],
    [28, 3, 4]
]

# Actual power consumption
Y = [10, 18, 7, 25, 15]

size = 10
genes = 4

# Calculate prediction error
def fitness(chromosome):
    error = 0

    for x, actual in zip(X, Y):
        predicted = (
            chromosome[0] * x[0] +
            chromosome[1] * x[1] +
            chromosome[2] * x[2] +
            chromosome[3]
        )

        error += (actual - predicted) ** 2

    return error / len(Y)

# Generate random chromosome
def create_chromosome():
    return [random.uniform(-2, 2) for _ in range(genes)]

# Initialize population
population = [
    create_chromosome() for _ in range(size)
]

# Gene Expression Optimization process
for iteration in range(10):

    # Evaluate and sort chromosomes
    population.sort(key=fitness)

    new_population = []

    for chromosome in population:

        # Select chromosome for modification
        new_chromosome = chromosome.copy()

        # Modify a randomly selected gene
        gene = random.randint(0, genes - 1)

        new_chromosome[gene] += random.uniform(-1, 1)

        # Keep the better solution
        if fitness(new_chromosome) < fitness(chromosome):
            new_population.append(new_chromosome)
        else:
            new_population.append(chromosome.copy())

    population = new_population

    # Find best chromosome
    best = min(population, key=fitness)

    print("Iteration:", iteration + 1,
          "Best Chromosome:", best,
          "Error:", round(fitness(best), 2))

# Final result
best = min(population, key=fitness)

print("\nBest Chromosome:", best)
print("Minimum Error:", round(fitness(best), 2))

# Display predictions
print("\nPower Consumption Predictions:")

for x, actual in zip(X, Y):
    predicted = (
        best[0] * x[0] +
        best[1] * x[1] +
        best[2] * x[2] +
        best[3]
    )

    print("Actual:", actual,
          "Predicted:", round(predicted, 2))
