
import random
import math

# Fitness function: waiting time
def fitness(x):
    return (x - 30)**2 + 10

# Levy flight using Mantegna's algorithm
def levy_flight():
    beta = 1.5

    sigma = (
        math.gamma(1 + beta) *
        math.sin(math.pi * beta / 2) /
        (math.gamma((1 + beta) / 2) *
         beta * 2**((beta - 1) / 2))
    ) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / beta))

# Initialize nests
nests = [random.randint(10, 60) for _ in range(5)]
best = min(nests, key=fitness)

# Cuckoo Search
for iteration in range(10):

    for i in range(5):

        # Generate new solution using Levy flight
        new = round(nests[i] + 5 * levy_flight())
        new = max(10, min(60, new))

        # Replace a random nest if better
        j = random.randrange(5)

        if fitness(new) < fitness(nests[j]):
            nests[j] = new

    # Abandon the worst nest
    worst = max(range(5), key=lambda i: fitness(nests[i]))
    nests[worst] = random.randint(10, 60)

    # Update best solution
    current = min(nests, key=fitness)

    if fitness(current) < fitness(best):
        best = current

    print("Iteration:", iteration + 1,
          "Best Green Time:", best,
          "Waiting Time:", fitness(best))

print("\nOptimal Green Time:", best)
print("Minimum Waiting Time:", fitness(best))
