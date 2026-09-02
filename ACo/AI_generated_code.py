import random
import matplotlib.pyplot as plt
import time


class Delivery:
    def __init__(self, id, location, coordinates, deadline, weight):
        self.id = id
        self.location = location
        self.coordinates = coordinates
        self.deadline = deadline
        self.weight = weight


class Vehicle:
    def __init__(self, id, name, weight):
        self.id = id
        self.name = name
        self.weight = weight


class Antcolony:

    def __init__(self):
        self.deliveries = []
        self.vehicles = []

        # ACO parameters
        self.alpha = 1.0       # pheromone importance
        self.beta = 3.0        # heuristic importance

        self.evaporation_rate = 0.2

        # Penalty parameters
        self.capacity_penalty = 20.0
        self.deadline_penalty = 20.0

        # Exploration
        self.exploration_rate = 0.05

        # Prevent pheromone from becoming extreme
        self.min_pheromone = 0.01
        self.max_pheromone = 10.0

        self.pheromone = None
        self.distance = None

    # ---------------------------------------------------------
    # DISTANCE MATRIX
    # ---------------------------------------------------------

    def calculate_distance(self):

        n = len(self.deliveries)

        self.distance = [
            [0.0 for _ in range(n)]
            for _ in range(n)
        ]

        for i in range(n):
            x1, y1 = self.deliveries[i].coordinates

            for j in range(n):
                x2, y2 = self.deliveries[j].coordinates

                self.distance[i][j] = (
                    (x1 - x2) ** 2 +
                    (y1 - y2) ** 2
                ) ** 0.5

    # ---------------------------------------------------------
    # INITIAL PHEROMONE
    # ---------------------------------------------------------

    def initialise_pheromone(self):

        n = len(self.deliveries)
        v = len(self.vehicles)

        self.pheromone = [
            [
                [1.0 for _ in range(n)]
                for _ in range(n)
            ]
            for _ in range(v)
        ]

    # ---------------------------------------------------------
    # HEURISTIC
    # ---------------------------------------------------------

    def heuristic(self, vehicle, current, nxt, current_load):

        distance = self.distance[current][nxt]

        # Basic distance heuristic
        distance_score = 1.0 / (distance + 1e-9)

        delivery = self.deliveries[nxt]
        vehicle_capacity = self.vehicles[vehicle].weight

        # -----------------------------------------------------
        # Capacity consideration
        #
        # This does NOT forbid overweight solutions.
        # It only makes them less attractive during construction.
        # -----------------------------------------------------

        new_load = current_load + delivery.weight

        overload = max(
            0.0,
            new_load - vehicle_capacity
        )

        capacity_factor = 1.0 / (1.0 + overload)

        # -----------------------------------------------------
        # Deadline consideration
        #
        # Estimate arrival distance.
        # -----------------------------------------------------

        arrival = current_load * 0.0 + distance

        lateness = max(
            0.0,
            arrival - delivery.deadline
        )

        deadline_factor = 1.0 / (1.0 + lateness)

        # Combine local information
        h = (
            distance_score
            * capacity_factor
            * deadline_factor
        )

        return h

    # ---------------------------------------------------------
    # CHOOSE VEHICLE + DELIVERY
    # ---------------------------------------------------------

    def calculate_probability(self, vp, visited, weights):

        choices = []
        scores = []

        for vehicle in range(len(self.vehicles)):

            current = vp[vehicle][-1]
            current_load = weights[vehicle]

            for delivery in range(1, len(self.deliveries)):

                if delivery in visited:
                    continue

                pheromone = self.pheromone[
                    vehicle
                ][
                    current
                ][
                    delivery
                ]

                h = self.heuristic(
                    vehicle,
                    current,
                    delivery,
                    current_load
                )

                score = (
                    pheromone ** self.alpha
                    *
                    h ** self.beta
                )

                choices.append(
                    (vehicle, delivery)
                )

                scores.append(score)

        if not choices:
            return None

        # -----------------------------------------------------
        # Random exploration
        # -----------------------------------------------------

        if random.random() < self.exploration_rate:
            return random.choice(choices)

        # Numerical protection
        total = sum(scores)

        if total <= 0 or not all(
            isinstance(x, (int, float)) and x >= 0
            for x in scores
        ):
            return random.choice(choices)

        return random.choices(
            choices,
            weights=scores,
            k=1
        )[0]

    # ---------------------------------------------------------
    # CALCULATE COMPLETE ROUTE COST
    # ---------------------------------------------------------

    def calculate_solution_cost(self, vp):

        total_distance = 0.0
        total_capacity_penalty = 0.0
        total_deadline_penalty = 0.0

        vehicle_details = []

        for vehicle in range(len(self.vehicles)):

            route = vp[vehicle]

            distance = 0.0
            load = 0.0
            deadline_penalty = 0.0

            # Start at warehouse
            cumulative_distance = 0.0

            for k in range(1, len(route)):

                previous = route[k - 1]
                current = route[k]

                d = self.distance[previous][current]

                distance += d
                cumulative_distance += d

                # Warehouse doesn't have a delivery penalty
                if current != 0:

                    delivery = self.deliveries[current]

                    load += delivery.weight

                    lateness = max(
                        0.0,
                        cumulative_distance - delivery.deadline
                    )

                    deadline_penalty += lateness

            # Capacity violation
            capacity = self.vehicles[vehicle].weight

            overload = max(
                0.0,
                load - capacity
            )

            capacity_penalty = (
                overload ** 2
                * self.capacity_penalty
            )

            deadline_cost = (
                deadline_penalty
                * self.deadline_penalty
            )

            total_distance += distance
            total_capacity_penalty += capacity_penalty
            total_deadline_penalty += deadline_cost

            vehicle_details.append({
                "distance": distance,
                "load": load,
                "capacity": capacity,
                "overload": overload,
                "deadline_penalty": deadline_penalty,
                "capacity_penalty": capacity_penalty,
            })

        total_cost = (
            total_distance
            + total_capacity_penalty
            + total_deadline_penalty
        )

        return (
            total_cost,
            total_distance,
            vehicle_details
        )

    # ---------------------------------------------------------
    # BUILD ONE ANT
    # ---------------------------------------------------------

    def build_ant(self):

        number_of_vehicles = len(self.vehicles)

        # Every vehicle starts at warehouse
        vp = [
            [0]
            for _ in range(number_of_vehicles)
        ]

        visited = {0}

        weights = [
            0.0
            for _ in range(number_of_vehicles)
        ]

        while len(visited) < len(self.deliveries):

            result = self.calculate_probability(
                vp,
                visited,
                weights
            )

            if result is None:
                break

            vehicle, delivery = result

            current = vp[vehicle][-1]

            vp[vehicle].append(delivery)

            visited.add(delivery)

            weights[vehicle] += (
                self.deliveries[delivery].weight
            )

        # Return every vehicle to warehouse
        for vehicle in range(number_of_vehicles):
            vp[vehicle].append(0)

        return vp

    # ---------------------------------------------------------
    # PHEROMONE UPDATE
    # ---------------------------------------------------------

    def update_pheromone(self, best_route, best_cost):

        n = len(self.deliveries)

        # Evaporation
        for vehicle in range(len(self.vehicles)):

            for i in range(n):

                for j in range(n):

                    self.pheromone[vehicle][i][j] *= (
                        1.0 - self.evaporation_rate
                    )

        # Global-best deposit
        deposit = 1.0 / (best_cost + 1e-9)

        for vehicle in range(len(self.vehicles)):

            route = best_route[vehicle]

            for k in range(1, len(route)):

                previous = route[k - 1]
                current = route[k]

                self.pheromone[
                    vehicle
                ][
                    previous
                ][
                    current
                ] += deposit

        # Clamp pheromone
        for vehicle in range(len(self.vehicles)):

            for i in range(n):

                for j in range(n):

                    self.pheromone[vehicle][i][j] = max(
                        self.min_pheromone,
                        min(
                            self.max_pheromone,
                            self.pheromone[vehicle][i][j]
                        )
                    )

    # ---------------------------------------------------------
    # MAIN ACO
    # ---------------------------------------------------------

    def Generate(
        self,
        iterations=500,
        ants_per_iteration=100
    ):

        global_best = None

        costs = []
        distances = []

        start_time = time.time()

        for iteration in range(iterations):

            iteration_best = None

            for _ in range(ants_per_iteration):

                route = self.build_ant()

                cost, distance, details = (
                    self.calculate_solution_cost(route)
                )

                candidate = (
                    route,
                    cost,
                    distance,
                    details
                )

                if (
                    iteration_best is None
                    or cost < iteration_best[1]
                ):
                    iteration_best = candidate

            # -------------------------------------------------
            # Global best
            # -------------------------------------------------

            if (
                global_best is None
                or iteration_best[1] < global_best[1]
            ):
                global_best = iteration_best

            # -------------------------------------------------
            # Pheromone update using GLOBAL best
            # -------------------------------------------------

            self.update_pheromone(
                global_best[0],
                global_best[1]
            )

            costs.append(global_best[1])
            distances.append(global_best[2])

            if iteration % 10 == 0:

                print(
                    f"Iteration {iteration:4d} | "
                    f"Iteration Best: {iteration_best[1]:10.2f} | "
                    f"Global Best: {global_best[1]:10.2f}"
                )

        elapsed = time.time() - start_time

        # -----------------------------------------------------
        # RESULTS
        # -----------------------------------------------------

        print("\n" + "=" * 60)
        print("FINAL RESULT")
        print("=" * 60)

        print(
            f"Global Best Cost     : {global_best[1]:.2f}"
        )

        print(
            f"Global Best Distance : {global_best[2]:.2f}"
        )

        print(
            f"Execution Time       : {elapsed:.2f} seconds"
        )

        print("\nRoutes:")

        for vehicle in range(len(self.vehicles)):

            route = global_best[0][vehicle]
            details = global_best[3][vehicle]

            names = [
                self.deliveries[node].location
                for node in route
            ]

            print(
                f"\nVehicle {vehicle + 1} "
                f"({self.vehicles[vehicle].name})"
            )

            print(
                " -> ".join(names)
            )

            print(
                f"Distance : {details['distance']:.2f}"
            )

            print(
                f"Load     : {details['load']:.2f} / "
                f"{details['capacity']:.2f}"
            )

            print(
                f"Overload : {details['overload']:.2f}"
            )

            print(
                f"Deadline penalty : "
                f"{details['deadline_penalty']:.2f}"
            )

            print(
                f"Capacity penalty : "
                f"{details['capacity_penalty']:.2f}"
            )

        # -----------------------------------------------------
        # PLOTS
        # -----------------------------------------------------

        plt.figure(figsize=(10, 5))

        plt.plot(
            costs,
            label="Global Best Cost"
        )

        plt.xlabel("Iteration")
        plt.ylabel("Cost")
        plt.title("ACO Convergence")
        plt.legend()
        plt.grid(True)

        plt.show()

        return global_best


# =============================================================
# DATA
# =============================================================

ACO = Antcolony()

ACO.deliveries.append(
    Delivery(0, "Warehouse", (50, 50), 0, 5)
)

ACO.deliveries.append(
    Delivery(1, "Avadi", (20, 75), 203.6, 5)
)

ACO.deliveries.append(
    Delivery(2, "Adyar", (65, 20), 63.4, 10)
)

ACO.deliveries.append(
    Delivery(3, "Ambattur", (25, 65), 188.5, 10)
)

ACO.deliveries.append(
    Delivery(4, "Velachery", (60, 30), 44.6, 10)
)

ACO.deliveries.append(
    Delivery(5, "Porur", (30, 55), 163.8, 10)
)

ACO.deliveries.append(
    Delivery(6, "Mylapore", (58, 25), 51.8, 15)
)

ACO.deliveries.append(
    Delivery(7, "Tambaram", (55, 10), 94.3, 10)
)

ACO.deliveries.append(
    Delivery(8, "Anna Nagar", (35, 60), 173.4, 5)
)

ACO.deliveries.append(
    Delivery(9, "Guindy", (52, 35), 31.8, 5)
)

ACO.deliveries.append(
    Delivery(10, "Poonamallee", (15, 60), 224.9, 15)
)

ACO.deliveries.append(
    Delivery(11, "Nungambakkam", (42, 45), 12.7, 10)
)

ACO.deliveries.append(
    Delivery(12, "Sholinganallur", (70, 15), 73.0, 15)
)


# =============================================================
# VEHICLES
# =============================================================

ACO.vehicles.append(
    Vehicle(0, "V1", 40)
)

ACO.vehicles.append(
    Vehicle(1, "V2", 50)
)

ACO.vehicles.append(
    Vehicle(2, "V3", 30)
)


# =============================================================
# RUN
# =============================================================

ACO.calculate_distance()
ACO.initialise_pheromone()

best = ACO.Generate(
    iterations=500,
    ants_per_iteration=100
)
