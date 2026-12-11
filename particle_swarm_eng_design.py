
import random

# Objective function: minimize design cost
def fitness(x):
    return x ** 2

# Initialize particles
particles = [random.uniform(-10, 10) for _ in range(5)]
velocities = [random.uniform(-1, 1) for _ in range(5)]

pbest = particles.copy()
gbest = min(particles, key=fitness)

# Particle Swarm Optimization
for iteration in range(10):
    for i in range(5):
        r1 = random.random()
        r2 = random.random()

        velocities[i] = (
            0.5 * velocities[i]
            + 1.5 * r1 * (pbest[i] - particles[i])
            + 1.5 * r2 * (gbest - particles[i])
        )

        particles[i] += velocities[i]

        if fitness(particles[i]) < fitness(pbest[i]):
            pbest[i] = particles[i]

        if fitness(particles[i]) < fitness(gbest):
            gbest = particles[i]

    print("Iteration:", iteration + 1,
          "Best design:", round(gbest, 4),
          "Cost:", round(fitness(gbest), 4))

print("Optimal design:", round(gbest, 4))
print("Minimum cost:", round(fitness(gbest), 4))
