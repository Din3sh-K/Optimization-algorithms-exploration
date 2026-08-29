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
start = 1
goal = 19
def attract(p,d):
    return p/d
# atractiveness = {}
def calculate_attractiveness(i,visited):
    attr = [0]*len(distance[0])
    for j in adj[i]:

        attr[j] = (pheromone[i][j]**alpha/distance[i][j]**beta if j not in visited else 0)
    return attr
def prob(i,visited):
    probs = [0]*len(distance[0])
    attr = calculate_attractiveness(i,visited)
    for j in range(len(attr)):
        probs[j] = 0 if attr[j] == 0 else (attr[j]/sum(attr))
    return probs
def calc_dist(x1,x2,y1,y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

# MAIN
import random
length = 2
alpha = 1
beta = 3
distance = [[0]*len(locations) for i in range(len(locations))]
for i in range(len(locations)):
    for j in range(len(locations)):
        distance[i][j] = calc_dist(locations[i][1],locations[j][1],locations[i][2],locations[j][2])

pheromone = [[0 if i==j else 1 for j in range(len(distance[0])) ]for i in range(len(distance))]

adj = {
    0: [1, 11, 12, 14],              # Warehouse

    1: [0, 2, 11, 14],               # Anna Nagar
    2: [1, 3, 14, 15],               # Ambattur
    3: [2, 15],                       # Avadi

    4: [5, 15, 16],                  # Porur
    5: [4, 6, 7, 9],                 # Guindy
    6: [5, 7, 11, 13],               # T Nagar
    7: [5, 6, 9, 16, 18, 19],        # Velachery

    8: [16, 17],                     # Tambaram
    9: [5, 7, 10, 13],               # Adyar
    10: [9, 12, 13],                 # Mylapore

    11: [0, 1, 6, 12, 13],           # Nungambakkam
    12: [0, 10, 11, 13, 14],         # Egmore
    13: [6, 9, 10, 11, 12],           # Royapettah

    14: [0, 1, 2, 12],               # Perambur
    15: [2, 3, 4],                   # Poonamallee
    16: [4, 7, 8, 18],               # Chromepet

    17: [8, 18],                     # Sholinganallur
    18: [7, 16, 17, 19],             # Thoraipakkam
    19: [7, 18]                      # Madipakkam
}

choices = [i for i in range(len(distance))]
evaporation_rate = 0.2

#print(prob(0,[]))
# visited = []
GB = None
for i in range(100):
    deposit = [[0]*len(pheromone[0]) for i in range(len(pheromone))]
    curr_best = None
    for i in range(100):
        
        path = [start]
        visited = set()
        visited.add(start)
        curr = start
        dist = 0
        while 1:
            weights = prob(curr,visited)
            if sum(weights) ==0 or curr == goal:
                break
            next = random.choices(choices,weights,k = 1)[0]
            dist += distance[curr][next]
            path.append(next)
            visited.add(next)
            curr = next
        # dist += distance[path[-1]][0]
        # path.append(0)
        for i in range(1,len(path)):
            deposit[path[i-1]][path[i]] += ((1/dist))
            deposit[path[i]][path[i-1]] += ((1/dist))
        if not curr_best or curr_best[1]>dist:
            curr_best = (path,dist)
    if not GB or GB[1] > curr_best[1]:
        GB = curr_best
    for i in range(len(pheromone)):
        for j in range(len(pheromone[0])):
            pheromone[i][j] = ((pheromone[i][j]*(1-evaporation_rate)) + deposit[i][j])
            # pheromone[j][i] = ((pheromone[j][i]*(1-evaporation_rate)) + deposit[j][i])
    print("BEST Path : ",*[locations[i][0] for i in GB[0]])
    
    # # print("Curr best path : ",curr_best[0])
    # print("Curr best dist : ",curr_best[1])
    
    # # for i in pheromone:
    # #     print(*i)
    print("="*40)
import itertools

def brute_force_tsp(distance):
    cities = list(range(1, len(distance)))

    best_path = None
    best_dist = float('inf')

    for perm in itertools.permutations(cities):
        path = [0] + list(perm) + [0]

        dist = 0
        for i in range(len(path) - 1):
            dist += distance[path[i]][path[i + 1]]

        if dist < best_dist:
            best_dist = dist
            best_path = path

    return best_path, best_dist
print("Global Best dist : ",GB[1])
print("BEST Path : ",*[locations[i][0] for i in GB[0]])
# BF = brute_force_tsp(distance)
# print("Brute force BEST Cost: ",BF[1])
# print("Brute force BEST Path: ",*[locations[i][0] for i in BF[0]])

'''
prob = {}
def calculate_probability():
    for i in choices:
        prob[i] = (atractiveness[i]/sum(atractiveness.values()))
for j in range(50):
    count = {'B':0,'C':0}

    calculate_attractiveness()
    calculate_probability()
    for i in range(100):
        count[random.choices(choices,weights=prob.values(),k=1)[0]] +=1
    for i in choices:
        pheromone[i] = ((pheromone[i]*(1-evaporation_rate))+(count[i]*(1/distance[i])))
    
    print("Iteration :",j)
    print("COUNT : ",count)
    print("Pheromone :",pheromone)
    print('-'*50)


'''