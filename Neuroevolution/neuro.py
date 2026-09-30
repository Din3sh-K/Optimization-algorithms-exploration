import random
import math


# ============================================================
# 1. XOR DATASET
# ============================================================

X = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]

Y = [0, 1, 1, 0]


# ============================================================
# 2. ACTIVATION FUNCTION
# ============================================================

def sigmoid(x):
    return 1 / (1 + math.exp(-x))


# ============================================================
# 3. NEURAL NETWORK
# ============================================================

class NeuralNetwork:

    def __init__(self):
        """
        Network:

        Input layer:  2 neurons
        Hidden layer: 4 neurons
        Output layer: 1 neuron

        2 → 4 → 1
        """

        # Input -> Hidden
        #
        # 4 hidden neurons
        # each hidden neuron has 2 weights
        #
        # Shape:
        # [
        #   [w1, w2],
        #   [w3, w4],
        #   [w5, w6],
        #   [w7, w8]
        # ]

        self.weights_input_hidden = [
            [random.uniform(-1, 1) for _ in range(2)]
            for _ in range(4)
        ]

        # Hidden biases

        self.bias_hidden = [
            random.uniform(-1, 1)
            for _ in range(4)
        ]

        # Hidden -> Output
        #
        # Output has 4 incoming weights

        self.weights_hidden_output = [
            random.uniform(-1, 1)
            for _ in range(4)
        ]

        # Output bias

        self.bias_output = random.uniform(-1, 1)


    # --------------------------------------------------------
    # Forward pass
    # --------------------------------------------------------

    def predict(self, inputs):

        # ----------------------------
        # Input → Hidden
        # ----------------------------

        hidden = []

        for i in range(4):

            weighted_sum = 0

            for j in range(2):
                weighted_sum += (
                    inputs[j]
                    * self.weights_input_hidden[i][j]
                )

            weighted_sum += self.bias_hidden[i]

            hidden_value = sigmoid(weighted_sum)

            hidden.append(hidden_value)


        # ----------------------------
        # Hidden → Output
        # ----------------------------

        output_sum = 0

        for i in range(4):
            output_sum += (
                hidden[i]
                * self.weights_hidden_output[i]
            )

        output_sum += self.bias_output

        output = sigmoid(output_sum)

        return output


# ============================================================
# 4. FITNESS FUNCTION
# ============================================================

def calculate_fitness(network):

    error = 0

    for inputs, expected in zip(X, Y):

        prediction = network.predict(inputs)

        error += (prediction - expected) ** 2

    # Smaller error = better
    #
    # But GA normally maximizes fitness.
    #
    # Therefore:
    #
    # fitness = 1 / (1 + error)

    fitness = 1 / (1 + error)

    return fitness


# ============================================================
# 5. CREATE INITIAL POPULATION
# ============================================================

POPULATION_SIZE = 200

population = [
    NeuralNetwork()
    for _ in range(POPULATION_SIZE)
]


# ============================================================
# 6. SELECTION
# ============================================================

def select_parent(population):

    # Tournament selection
    #
    # Randomly choose 5 networks.
    # Return the one with highest fitness.

    tournament = random.sample(population, 5)

    winner = max(
        tournament,
        key=calculate_fitness
    )

    return winner


# ============================================================
# 7. CROSSOVER
# ============================================================

def crossover(parent1, parent2):

    child = NeuralNetwork()

    # --------------------------------
    # Input → Hidden weights
    # --------------------------------

    for i in range(4):

        for j in range(2):

            if random.random() < 0.5:

                child.weights_input_hidden[i][j] = (
                    parent1.weights_input_hidden[i][j]
                )

            else:

                child.weights_input_hidden[i][j] = (
                    parent2.weights_input_hidden[i][j]
                )


    # --------------------------------
    # Hidden biases
    # --------------------------------

    for i in range(4):

        if random.random() < 0.5:

            child.bias_hidden[i] = parent1.bias_hidden[i]

        else:

            child.bias_hidden[i] = parent2.bias_hidden[i]


    # --------------------------------
    # Hidden → Output
    # --------------------------------

    for i in range(4):

        if random.random() < 0.5:

            child.weights_hidden_output[i] = (
                parent1.weights_hidden_output[i]
            )

        else:

            child.weights_hidden_output[i] = (
                parent2.weights_hidden_output[i]
            )


    # --------------------------------
    # Output bias
    # --------------------------------

    if random.random() < 0.5:

        child.bias_output = parent1.bias_output

    else:

        child.bias_output = parent2.bias_output


    return child


# ============================================================
# 8. MUTATION
# ============================================================

MUTATION_RATE = 0.1
MUTATION_STRENGTH = 0.5


def mutate(network):

    # --------------------------------
    # Input → Hidden
    # --------------------------------

    for i in range(4):

        for j in range(2):

            if random.random() < MUTATION_RATE:

                network.weights_input_hidden[i][j] += (
                    random.gauss(0, MUTATION_STRENGTH)
                )


    # --------------------------------
    # Hidden biases
    # --------------------------------

    for i in range(4):

        if random.random() < MUTATION_RATE:

            network.bias_hidden[i] += (
                random.gauss(0, MUTATION_STRENGTH)
            )


    # --------------------------------
    # Hidden → Output
    # --------------------------------

    for i in range(4):

        if random.random() < MUTATION_RATE:

            network.weights_hidden_output[i] += (
                random.gauss(0, MUTATION_STRENGTH)
            )


    # --------------------------------
    # Output bias
    # --------------------------------

    if random.random() < MUTATION_RATE:

        network.bias_output += (
            random.gauss(0, MUTATION_STRENGTH)
        )


# ============================================================
# 9. EVOLUTION
# ============================================================

GENERATIONS = 1000

ELITE_COUNT = 10


for generation in range(GENERATIONS):

    # --------------------------------
    # Calculate fitness
    # --------------------------------

    population.sort(
        key=calculate_fitness,
        reverse=True
    )

    best_network = population[0]

    best_fitness = calculate_fitness(best_network)


    # --------------------------------
    # Print progress
    # --------------------------------

    if generation % 50 == 0:

        print(
            f"Generation: {generation:4d} "
            f"Best fitness: {best_fitness:.6f}"
        )


    # --------------------------------
    # Stop if solved
    # --------------------------------

    # if best_fitness > 0.99:

    #     print("\nSolved!")




    # --------------------------------
    # Create next generation
    # --------------------------------

    new_population = []


    # ELITISM
    #
    # Keep the best networks unchanged.

    for i in range(ELITE_COUNT):

        new_population.append(
            population[i]
        )


    # --------------------------------
    # Fill remaining population
    # --------------------------------

    while len(new_population) < POPULATION_SIZE:

        parent1 = select_parent(population)

        parent2 = select_parent(population)

        child = crossover(
            parent1,
            parent2
        )

        mutate(child)

        new_population.append(child)


    population = new_population


# ============================================================
# 10. TEST BEST NETWORK
# ============================================================

best_network = max(
    population,
    key=calculate_fitness
)


print("\nFinal Results")
print("-------------")

for inputs, expected in zip(X, Y):

    prediction = best_network.predict(inputs)

    print(
        f"{inputs} "
        f"Expected: {expected} "
        f"Prediction: {prediction:.4f} "
        f"Output: {round(prediction)}"
    )