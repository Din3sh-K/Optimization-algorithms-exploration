import time


# ============================================================
# LOCATIONS
# ============================================================

locations = {
    0: ("Warehouse", 13.0827, 80.2707),

    1: ("Anna Nagar", 13.0850, 80.2101),
    2: ("Ambattur", 13.1143, 80.1548),
    3: ("Avadi", 13.1067, 80.0968),
    4: ("Porur", 13.0358, 80.1560),
    5: ("Guindy", 13.0067, 80.2206),
    6: ("T Nagar", 13.0418, 80.2341),
    7: ("Velachery", 12.9815, 80.2180),
    8: ("Tambaram", 12.9249, 80.1000),
    9: ("Adyar", 13.0012, 80.2565),

    10: ("Mylapore", 13.0339, 80.2676),
    11: ("Nungambakkam", 13.0569, 80.2425),
    12: ("Egmore", 13.0732, 80.2609),
    13: ("Royapettah", 13.0520, 80.2630),
    14: ("Perambur", 13.1162, 80.2330),
    15: ("Poonamallee", 13.0487, 80.1105),
    16: ("Chromepet", 12.9516, 80.1462),
    17: ("Sholinganallur", 12.9010, 80.2279),
    18: ("Thoraipakkam", 12.9411, 80.2367),
    19: ("Madipakkam", 12.9626, 80.1986)
}


# ============================================================
# EUCLIDEAN DISTANCE
# ============================================================

def calc_dist(x1, x2, y1, y2):
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


# ============================================================
# BUILD DISTANCE MATRIX
# ============================================================

n = len(locations)

distance = [
    [0.0 for _ in range(n)]
    for _ in range(n)
]

for i in range(n):

    for j in range(n):

        distance[i][j] = calc_dist(
            locations[i][1],
            locations[j][1],
            locations[i][2],
            locations[j][2]
        )


# ============================================================
# HELD-KARP EXACT TSP
# ============================================================

def held_karp_tsp(distance):

    n = len(distance)

    start_time = time.time()

    # --------------------------------------------------------
    # dp[(mask, city)]
    #
    # mask = visited delivery locations
    # city = current last location
    #
    # Warehouse (0) is NOT included in mask.
    # --------------------------------------------------------

    dp = {}
    parent = {}

    # --------------------------------------------------------
    # INITIAL STATES
    # Warehouse -> city
    # --------------------------------------------------------

    for city in range(1, n):

        mask = 1 << (city - 1)

        dp[(mask, city)] = distance[0][city]

        parent[(mask, city)] = 0


    # --------------------------------------------------------
    # TOTAL NUMBER OF SUBSETS
    # --------------------------------------------------------

    total_masks = 2 ** (n - 1)

    print("=" * 65)
    print("HELD-KARP EXACT TSP SOLVER")
    print("=" * 65)

    print(f"Locations              : {n}")
    print(f"Delivery locations     : {n - 1}")
    print(f"DP subset count        : {total_masks:,}")
    print(f"Starting point         : {locations[0][0]}")
    print()


    # --------------------------------------------------------
    # DP
    # --------------------------------------------------------

    for size in range(2, n):

        size_start = time.time()

        print(
            f"Processing {size}/{n-1} "
            f"locations..."
        )

        for mask in range(1 << (n - 1)):

            # Only subsets of this size
            if mask.bit_count() != size:
                continue

            for last in range(1, n):

                last_bit = 1 << (last - 1)

                # Last city must belong to subset
                if not (mask & last_bit):
                    continue

                previous_mask = mask ^ last_bit

                best_cost = float("inf")
                best_previous = None

                # ------------------------------------------------
                # Try every possible previous city
                # ------------------------------------------------

                for previous in range(1, n):

                    previous_bit = 1 << (previous - 1)

                    if not (previous_mask & previous_bit):
                        continue

                    key = (previous_mask, previous)

                    if key not in dp:
                        continue

                    cost = (
                        dp[key]
                        + distance[previous][last]
                    )

                    if cost < best_cost:

                        best_cost = cost
                        best_previous = previous


                # Save best transition
                if best_previous is not None:

                    dp[(mask, last)] = best_cost

                    parent[(mask, last)] = best_previous


        size_time = time.time() - size_start
        total_time = time.time() - start_time

        print(
            f"    States stored : {len(dp):,}"
        )

        print(
            f"    Step time     : {size_time:.2f}s"
        )

        print(
            f"    Total time    : {total_time:.2f}s"
        )

        print()


    # ========================================================
    # ALL LOCATIONS VISITED
    # ========================================================

    full_mask = (1 << (n - 1)) - 1


    # ========================================================
    # FIND BEST FINAL CITY
    # ========================================================

    best_cost = float("inf")
    best_last = None

    for last in range(1, n):

        key = (full_mask, last)

        if key not in dp:
            continue

        # Return to warehouse
        cost = dp[key] + distance[last][0]

        if cost < best_cost:

            best_cost = cost
            best_last = last


    # --------------------------------------------------------
    # Safety check
    # --------------------------------------------------------

    if best_last is None:

        raise RuntimeError(
            "Could not find an optimal TSP route."
        )


    # ========================================================
    # RECONSTRUCT ROUTE
    # ========================================================

    route = []

    mask = full_mask
    last = best_last

    while last != 0:

        route.append(last)

        previous = parent[(mask, last)]

        mask ^= 1 << (last - 1)

        last = previous


    # Reverse because reconstruction happened backwards
    route.reverse()


    # Warehouse -> cities -> Warehouse
    route.insert(0, 0)
    route.append(0)


    elapsed = time.time() - start_time

    return route, best_cost, elapsed


# ============================================================
# RUN
# ============================================================

print()
print("Building Euclidean distance matrix...")

start = time.time()

route, optimal_cost, elapsed = held_karp_tsp(distance)


# ============================================================
# FINAL RESULT
# ============================================================

print()
print("=" * 65)
print("EXACT OPTIMAL RESULT")
print("=" * 65)

print(
    f"Optimal Cost : {optimal_cost:.15f}"
)

print()

print("Optimal Route:")

print(
    " -> ".join(
        locations[i][0]
        for i in route
    )
)

print()

print(
    f"Execution Time : {elapsed:.2f} seconds"
)

print("=" * 65)