import random
warehouse = {
    "location": "Warehouse",
    "coordinates": (50, 50)
}

delivaries = {
    0: {
    "location": "Warehouse",
    "coordinates": (50, 50),
        "deadline":0
    },
    1: {
        "location": "Avadi",
        "coordinates": (12, 78),
        "deadline": 8
    },

    2: {
        "location": "Adyar",
        "coordinates": (83, 21),
        "deadline": 5
    },

    3: {
        "location": "Ambattur",
        "coordinates": (27, 91),
        "deadline": 12
    },

    4: {
        "location": "Velachery",
        "coordinates": (71, 34),
        "deadline": 7
    },

    5: {
        "location": "Porur",
        "coordinates": (18, 42),
        "deadline": 10
    },

    6: {
        "location": "Mylapore",
        "coordinates": (62, 16),
        "deadline": 4
    },

    7: {
        "location": "Tambaram",
        "coordinates": (91, 73),
        "deadline": 15
    },

    8: {
        "location": "Anna Nagar",
        "coordinates": (34, 63),
        "deadline": 6
    },

    9: {
        "location": "Guindy",
        "coordinates": (58, 39),
        "deadline": 9
    },

    10: {
        "location": "Poonamallee",
        "coordinates": (7, 24),
        "deadline": 11
    },

    11: {
        "location": "Nungambakkam",
        "coordinates": (45, 18),
        "deadline": 3
    },

    12: {
        "location": "Sholinganallur",
        "coordinates": (76, 82),
        "deadline": 14
    }
}
#===============================Supporting functions=======================================
def calc_dist(c1,c2):
    x1,y1 = c1
    x2,y2 = c2
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

def attractiveness(i,visited):
    attr = [0]*len(distance[0])
    for j in range(len(delivaries)):
        attr[j] = (pheromone[i][j]**alpha/distance[i][j]**beta if j not in visited else 0)
    return attr

def probability(i,visited):
    probs = [0]*len(distance[0])
    attr = attractiveness(i,visited)
    for j in range(len(attr)):
        probs[j] = 0 if attr[j] == 0 else (attr[j]/sum(attr))
    return probs

alpha = 1
beta = 2
distance = [[calc_dist(delivaries[i]["coordinates"],delivaries[j]["coordinates"] ) for j in range(len(delivaries))] for i in range(len(deliveries))]
pheromone = [[1 for i in range(len(delivaries))] for j in range(len(delivaries))]

for j in range(50):
    curr_best = None
    dispatch = [[0 for i in range(len(delivaries))] for j in range(len(delivaries))]
    for i in range(100):
        visited = set()
        path = [0]
        visited.add(0)
        curr = 0
        dist = 0
        while len(visited) <len(delivaries):
            prob = probability(curr,visited)
            nxt = random.choices([i for i in range(len(delivaries))],weights = prob,k = 1)[0]
            visited.add(nxt)
            path.append(nxt)
            dist += distance[curr][nxt]
            curr = nxt
        
        dist += distance[curr][0]
        path.append(0)
        for i in path[1:]:
            dispatch[path[i-1]][path[i]] += 1/dist
            dispatch[path[i]][path[i-1]] += 1/dist
        if not curr_best or curr_best[1]< dist:
            curr_best = (path,dist)
    for i in range(len(delivaries)):
        for j in range(len(delivaries)):
            pheromone[i][j] = ((pheromone[i][j]) + (dispatch[i][j])) 
    print("Best path: ",curr_best[0])
    print("Distance : ",curr_best[1])
    print("="*40)
    #print(path,dist)

# print(distance)
