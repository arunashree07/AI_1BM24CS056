import numpy as np
import matplotlib.pyplot as plt

# Define the objective function we want to minimize (e.g., a simple quadratic function)
def objective_function(x):
    return x**2 + 10 * np.sin(x)

# Simulated Annealing algorithm
def simulated_annealing(objective, bounds, n_iterations, step_size, temp):
    # Generate an initial point
    best = bounds[:, 0] + np.random.rand(len(bounds)) * (bounds[:, 1] - bounds[:, 0])
    best_eval = objective(best[0])

    # Current working solution
    curr, curr_eval = best, best_eval

    # Track history for visualization
    history = [curr[0]]

    for i in range(n_iterations):
        # Take a step
        candidate = curr + np.random.normal(0, step_size, size=len(bounds))
        # Clip to bounds
        candidate = np.clip(candidate, bounds[:, 0], bounds[:, 1])

        # Evaluate candidate point
        candidate_eval = objective(candidate[0])

        # Check if we should keep the new point
        if candidate_eval < best_eval:
            best, best_eval = candidate, candidate_eval

        # Difference in evaluation
        diff = candidate_eval - curr_eval

        # Temperature control
        t = temp / float(i + 1)

        # Calculate metropolis acceptance criterion probability
        metropolis = np.exp(-diff / t)

        # Accept the new state if it is better or according to the probability
        if diff < 0 or np.random.rand() < metropolis:
            curr, curr_eval = candidate, candidate_eval
            history.append(curr[0])

    return best, best_eval, history

# Parameter settings
np.random.seed(42)
bounds = np.asarray([[-10.0, 10.0]])
n_iterations = 1000
step_size = 0.5
temp = 10.0

# Run the algorithm
best, score, history = simulated_annealing(objective_function, bounds, n_iterations, step_size, temp)
print('Done!')
print(f'Best Solution: f({best[0]:.5f}) = {score:.5f}')


x = np.linspace(-10, 10, 1000)
y = objective_function(x)

plt.figure(figsize=(12, 6))
plt.plot(x, y, label='Objective Function', color='gray', linestyle='--' if hasattr(plt, 'style') else '-')
plt.scatter(history, [objective_function(val) for val in history], c=range(len(history)), cmap='viridis', s=15, label='Search Path')
plt.scatter(best, score, color='red', marker='*', s=150, label='Best Found Optimum')
plt.title('Simulated Annealing Optimization Path')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.colorbar(label='Iteration Progress')
plt.show()
     
