import random

# Define the function to be maximized
def objective_function(x):
    return -x**2 + 4*x + 10

# Define the hill climbing algorithm
def hill_climbing(starting_point, step_size=0.1, max_iterations=1000):
    current_solution = starting_point
    current_value = objective_function(current_solution)

    for i in range(max_iterations):
        print(f"Iteration {i}: Current Solution = {current_solution}, Objective Value = {current_value}")
        # Generate neighboring solutions
        neighbor_solutions = [current_solution + step_size, current_solution - step_size]

        # Evaluate the neighbors
        neighbor_values = [objective_function(neighbor) for neighbor in neighbor_solutions]

        # Find the best neighbor
        best_neighbor_index = neighbor_values.index(max(neighbor_values))
        best_neighbor_value = neighbor_values[best_neighbor_index]
        best_neighbor_solution = neighbor_solutions[best_neighbor_index]

        # If the best neighbor is better than the current solution, move to that neighbor
        if best_neighbor_value > current_value:
            current_solution = best_neighbor_solution
            current_value = best_neighbor_value
        else:
            # If no improvement, break out of the loop
            break

    return current_solution, current_value

# Main function
if __name__ == "__main__":
    # Starting point for the hill climbing algorithm (randomly selected)
    starting_point = random.uniform(-10, 10)

    # Run the hill climbing algorithm
    solution, value = hill_climbing(starting_point)
    print("Starting_point:", starting_point)
    print(f"Optimal Solution: {solution}")
    print(f"Objective Function Value: {value}")
