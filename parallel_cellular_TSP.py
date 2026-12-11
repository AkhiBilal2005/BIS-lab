
import random

# Distance matrix
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = 4
size = 3

# Calculate route distance
def fitness(route):
    total = 0
    for i in range(n):
        total += dist[route[i]][route[i + 1]]
    return total

# Generate random route
def create_route():
    cities = list(range(1, n))
    random.shuffle(cities)
    return [0] + cities + [0]

# Initialize 2D grid
grid = [
    [create_route() for _ in range(size)]
    for _ in range(size)
]

# Cellular optimization
for iteration in range(10):

    new_grid = [[route.copy() for route in row] for row in grid]

    for i in range(size):
        for j in range(size):

            neighbours = [grid[i][j]]

            for a in range(-1, 2):
                for b in range(-1, 2):

                    if a == 0 and b == 0:
                        continue

                    x = i + a
                    y = j + b

                    if 0 <= x < size and 0 <= y < size:
                        neighbours.append(grid[x][y])

            best = min(neighbours, key=fitness)

            # Create a new route by swapping two cities
            new_route = best.copy()
            p, q = random.sample(range(1, n), 2)
            new_route[p], new_route[q] = new_route[q], new_route[p]

            if fitness(new_route) < fitness(best):
                new_grid[i][j] = new_route
            else:
                new_grid[i][j] = best.copy()

    grid = new_grid

    best_route = min(
        [route for row in grid for route in row],
        key=fitness
    )

    print("Iteration:", iteration + 1,
          "Best Route:", best_route,
          "Distance:", fitness(best_route))

# Final result
best_route = min(
    [route for row in grid for route in row],
    key=fitness
)

print("\nOptimal Route:", best_route)
print("Minimum Distance:", fitness(best_route))
