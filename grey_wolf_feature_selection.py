
import random

# Fitness function: maximize selected useful features
def fitness(wolf):
    target = [1, 0, 1, 1]
    return sum(a == b for a, b in zip(wolf, target))

wolves = [
    [random.randint(0, 1) for _ in range(4)]
    for _ in range(5)
]

# GWO algorithm
for iteration in range(10):

    wolves.sort(key=fitness, reverse=True)

    alpha = wolves[0].copy()
    beta = wolves[1].copy()
    delta = wolves[2].copy()

    a = 2 - 2 * iteration / 10

    for i in range(5):
        for j in range(4):

            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D1 = abs(C * alpha[j] - wolves[i][j])
            D2 = abs(C * beta[j] - wolves[i][j])
            D3 = abs(C * delta[j] - wolves[i][j])

            X1 = alpha[j] - A * D1
            X2 = beta[j] - A * D2
            X3 = delta[j] - A * D3

            position = (X1 + X2 + X3) / 3

            wolves[i][j] = 1 if position > 0.5 else 0

    print("Iteration:", iteration + 1,
          "Best Wolf:", alpha,
          "Fitness:", fitness(alpha))

wolves.sort(key=fitness, reverse=True)

print("\nBest Feature Combination:", wolves[0])
print("Best Fitness:", fitness(wolves[0]))
