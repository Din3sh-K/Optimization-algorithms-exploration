
# ============================================================
# EXACT DP SOLVER
# Single Vehicle Route
#
# Cost =
# Total Distance + penalty_weight * Deadline Penalty
# ============================================================

def exact_dp(delivaries, distance, penalty_weight=15):

    n = len(delivaries)

    # DP[(mask, last)] =
    #
    # List of:
    # (distance_so_far, penalty_so_far, path)
    #
    dp = {}

    # Start from warehouse
    start_mask = 1 << 0

    dp[(start_mask, 0)] = [
        (0.0, 0.0, [0])
    ]


    # ========================================================
    # BUILD DP STATES
    # ========================================================

    for mask_size in range(1, n + 1):

        current_states = [
            (mask, last)
            for (mask, last) in list(dp.keys())
            if mask.bit_count() == mask_size
        ]

        for mask, last in current_states:

            labels = list(dp[(mask, last)])

            for distance_so_far, penalty_so_far, path in labels:

                # Try all unvisited delivery locations
                for nxt in range(1, n):

                    if mask & (1 << nxt):
                        continue


                    # ----------------------------------------
                    # New travel distance
                    # ----------------------------------------

                    new_distance = (
                        distance_so_far
                        + distance[last][nxt]
                    )


                    # ----------------------------------------
                    # Deadline penalty
                    # ----------------------------------------

                    new_penalty = penalty_so_far

                    deadline = delivaries[nxt]["deadline"]

                    if new_distance > deadline:

                        new_penalty += (
                            new_distance - deadline
                        )


                    # ----------------------------------------
                    # New state
                    # ----------------------------------------

                    new_mask = (
                        mask | (1 << nxt)
                    )

                    key = (
                        new_mask,
                        nxt
                    )

                    new_label = (
                        new_distance,
                        new_penalty,
                        path + [nxt]
                    )


                    if key not in dp:

                        dp[key] = [
                            new_label
                        ]

                    else:

                        dp[key].append(
                            new_label
                        )


        # ====================================================
        # PARETO PRUNING
        # ====================================================

        states_to_prune = [
            key
            for key in dp
            if key[0].bit_count() == mask_size + 1
        ]

        for key in states_to_prune:

            labels = dp[key]

            nondominated = []

            for label in labels:

                d1, p1, path1 = label

                dominated = False

                for other in labels:

                    d2, p2, path2 = other

                    if (
                        d2 <= d1
                        and p2 <= p1
                        and (
                            d2 < d1
                            or p2 < p1
                        )
                    ):

                        dominated = True
                        break


                if not dominated:

                    nondominated.append(
                        label
                    )


            dp[key] = nondominated


    # ========================================================
    # CLOSE TOUR
    # ========================================================

    full_mask = (
        (1 << n) - 1
    )

    best = None


    for last in range(1, n):

        key = (
            full_mask,
            last
        )

        if key not in dp:
            continue


        for distance_so_far, penalty, path in dp[key]:

            # Return to warehouse
            total_distance = (
                distance_so_far
                + distance[last][0]
            )


            total_cost = (
                total_distance
                + penalty_weight * penalty
            )


            complete_path = (
                path + [0]
            )


            if (
                best is None
                or total_cost < best[1]
            ):

                best = (
                    complete_path,
                    total_cost,
                    total_distance,
                    penalty
                )


    return best

def calc_dist(c1,c2):
    x1,y1 = c1
    x2,y2 = c2
    return ((x1-x2)**2 + (y1-y2)**2)**0.5



# ============================================================
# CREATE DISTANCE MATRIX
# ============================================================

import time
delivaries = {
    0:  {"location": "Warehouse",      "coordinates": (50, 50), "deadline": 0,"weight":5},
    1:  {"location": "Avadi",          "coordinates": (20, 75), "deadline": 203.6,"weight":5},
    2:  {"location": "Adyar",          "coordinates": (65, 20), "deadline": 63.4,"weight":10},
    3:  {"location": "Ambattur",       "coordinates": (25, 65), "deadline": 188.5,"weight":10},
    4:  {"location": "Velachery",      "coordinates": (60, 30), "deadline": 44.6,"weight":10},
    5:  {"location": "Porur",          "coordinates": (30, 55), "deadline": 163.8,"weight":10},
    6:  {"location": "Mylapore",       "coordinates": (58, 25), "deadline": 51.8,"weight":15},
    7:  {"location": "Tambaram",       "coordinates": (55, 10), "deadline": 94.3,"weight":10},
    8:  {"location": "Anna Nagar",     "coordinates": (35, 60), "deadline": 173.4,"weight":5},
    9:  {"location": "Guindy",         "coordinates": (52, 35), "deadline": 31.8,"weight":5},
    10: {"location": "Poonamallee",    "coordinates": (15, 60), "deadline": 224.9,"weight":15},
    11: {"location": "Nungambakkam",   "coordinates": (42, 45), "deadline": 12.7,"weight":10},
    12: {"location": "Sholinganallur", "coordinates": (70, 15), "deadline": 73.0,"weight":15}
}
vehicles = {
    "V1":40,
    "V2":50,
    "V3":30
}
distance = [[calc_dist(delivaries[i]["coordinates"],delivaries[j]["coordinates"] ) for j in range(len(delivaries))] for i in range(len(delivaries))]

# ============================================================
# START DP
# ============================================================
def Output():
    start_time = time.perf_counter()


    dp_best = exact_dp(
        delivaries,
        distance,
        penalty_weight=15
    )


    end_time = time.perf_counter()

    dp_time = (
        end_time - start_time
    )


    # ============================================================
    # PRINT RESULTS
    # ============================================================

    print("\n========== EXACT DP RESULT ==========")


    print(
        "\nBest Path:"
    )

    print(
        " -> ".join(
            delivaries[i]["location"]
            for i in dp_best[0]
        )
    )


    print(
        "\nBest Cost:",
        round(dp_best[1], 4)
    )


    print(
        "Total Distance:",
        round(dp_best[2], 4)
    )


    print(
        "Total Deadline Penalty:",
        round(dp_best[3], 4)
    )


    print(
        "\nDP Solving Time:"
    )

    print(
        f"{dp_time:.9f} seconds"
    )

    print(
        f"{dp_time * 1000:.6f} ms"
    )
