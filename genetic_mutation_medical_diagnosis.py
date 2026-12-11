
import random

# 1 = symptom present, 0 = symptom absent
target = [1, 1, 0, 1]

# Fitness: number of symptoms matching the target
def fitness(chromosome):
    return sum(a == b for a, b in zip(chromosome, target))

# Create initial population
population = [
    [random.randint(0, 1) for _ in range(4)]
    for _ in range(6)
]

for generation in range(10):
    population.sort(key=fitness, reverse=True)

    best = population[0]
    print("Generation:", generation + 1,
          "Best:", best, "Fitness:", fitness(best))

    # Keep the two best solutions
    parent1 = population[0]
    parent2 = population[1]

    new_population = [parent1, parent2]

    while len(new_population) < 6:
        # Crossover
        child = parent1[:2] + parent2[2:]

        # Mutation
        i = random.randint(0, 3)
        child[i] = 1 - child[i]

        new_population.append(child)

    population = new_population

print("Best symptom pattern:", max(population, key=fitness))
