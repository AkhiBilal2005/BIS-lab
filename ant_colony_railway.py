
import random

# Distance between 4 cities
distances = [
    [0,  2,  4,  7],
    [2,  0,  3,  5],
    [4,  3,  0,  2],
    [7,  5,  2,  0]
]

n = 4
pheromone = [[1 for _ in range(n)] for _ in range(n)]

# ACO parameters
ants = 5
iterations = 10
alpha = 1
beta = 2
evaporation = 0.5

best_path = None
best_distance = float('inf')

for iteration in range(iterations):
    for ant in range(ants):

        path = [0]
        unvisited = list(range(1, n))

        while unvisited:
            current = path[-1]

            probabilities = [
                (pheromone[current][city] ** alpha) *
                ((1 / distances[current][city]) ** beta)
                for city in unvisited
            ]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            path.append(next_city)
            unvisited.remove(next_city)

        path.append(0)

        # Calculate total distance
        total = sum(
            distances[path[i]][path[i + 1]]
            for i in range(len(path) - 1)
        )

        if total < best_distance:
            best_distance = total
            best_path = path.copy()

        # Deposit pheromone
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            pheromone[a][b] += 1 / total
            pheromone[b][a] += 1 / total

    # Evaporate pheromone
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - evaporation)

print("Best Path:", best_path)
print("Shortest Distance:", best_distance)
