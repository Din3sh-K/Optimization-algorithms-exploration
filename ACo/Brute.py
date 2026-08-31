import math

delivaries = {
    0:  {"location": "Warehouse",      "coordinates": (50, 50), "deadline": 0},
    1:  {"location": "Avadi",          "coordinates": (20, 75), "deadline": 203.6},
    2:  {"location": "Adyar",          "coordinates": (65, 20), "deadline": 63.4},
    3:  {"location": "Ambattur",       "coordinates": (25, 65), "deadline": 188.5},
    4:  {"location": "Velachery",      "coordinates": (60, 30), "deadline": 44.6},
    5:  {"location": "Porur",          "coordinates": (30, 55), "deadline": 163.8},
    6:  {"location": "Mylapore",       "coordinates": (58, 25), "deadline": 51.8},
    7:  {"location": "Tambaram",       "coordinates": (55, 10), "deadline": 94.3},
    8:  {"location": "Anna Nagar",     "coordinates": (35, 60), "deadline": 173.4},
    9:  {"location": "Guindy",         "coordinates": (52, 35), "deadline": 31.8},
    10: {"location": "Poonamallee",    "coordinates": (15, 60), "deadline": 224.9},
    11: {"location": "Nungambakkam",   "coordinates": (42, 45), "deadline": 12.7},
    12: {"location": "Sholinganallur", "coordinates": (70, 15), "deadline": 73.0},
}

def dist_between(c1, c2):
    return math.dist(c1, c2)

distance = [[dist_between(delivaries[i]["coordinates"], delivaries[j]["coordinates"])
             for j in range(len(delivaries))] for i in range(len(delivaries))]

# My reference route: Warehouse->Nungambakkam->Guindy->Velachery->Mylapore->
# Adyar->Sholinganallur->Tambaram->Porur->Anna Nagar->Ambattur->Avadi->Poonamallee->Warehouse
path = [0, 11, 9, 4, 6, 2, 12, 7, 5, 8, 3, 1, 10, 0]

dist = 0
penalty = 0
for i in range(1, len(path) - 1):     # skip the final return-to-Warehouse leg
    dist += distance[path[i-1]][path[i]]
    loc = delivaries[path[i]]["location"]
    ddl = delivaries[path[i]]["deadline"]
    status = "LATE" if dist > ddl else "OK"
    print(f"{status:4s} {loc:15s} dist={dist:7.2f}  deadline={ddl:7.2f}")
    if dist > ddl:
        penalty += (dist - ddl)

dist += distance[path[-2]][path[-1]]   # add return-to-warehouse to total distance only
print("\nTotal penalty:", penalty)
print("Total distance (incl. return trip):", dist)