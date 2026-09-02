import random
import time
from Brute import Output
warehouse = {
    "location": "Warehouse",
    "coordinates": (50, 50)
}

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
    0:{"id":"V1","weight":40},
    1:{"id":"V2","weight":50},
    2:{"id":"V3","weight":30}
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
start_time = time.perf_counter()

alpha = 1
beta = 2
evaporation_rate = 0.2
distance = [[calc_dist(delivaries[i]["coordinates"],delivaries[j]["coordinates"] ) for j in range(len(delivaries))] for i in range(len(delivaries))]

pheromone = [[1 for i in range(len(delivaries))] for j in range(len(delivaries))]
Global_best = None

for j in range(500):
    curr_best = None
    dispatch = [[0 for i in range(len(delivaries))] for j in range(len(delivaries))]
  
    for i in range(100):
        visited = set()
        path = [0]
        
        visited.add(0)
        curr = 0
        dist = 0
        penalty = 0
        vp = [[0] for _ in range(len(vehicles))]
        weights = [0]*len(vehicles)
        while len(visited) <len(delivaries):
            prob = probability(curr,visited)
            nxt = random.choices([i for i in range(len(delivaries))],weights = prob,k = 1)[0]
            visited.add(nxt)
            path.append(nxt)
            dist += distance[curr][nxt]
            vehicle_index = random.randint(0,len(vehicles)-1)
            vp[vehicle_index].append(nxt)
            weights[vehicle_index] += delivaries[nxt]["weight"]
            penalty += (dist - delivaries[nxt]["deadline"]) if dist>delivaries[nxt]["deadline"] else 0
            curr = nxt
        weights = [weights[id] - vehicles[id]["weight"] if weights[id] - vehicles[id]["weight"] > 0 else 0 for id in range(len(vehicles))]
        dist += distance[curr][0]
        cost = dist + (penalty*15) + (sum(weights)*15)
        path.append(0)
        # for _ in range(len(vehicles)):
            # vp[_].append(0)
        for i in path[1:]:
            dispatch[path[i-1]][path[i]] += (1/cost)
            dispatch[path[i]][path[i-1]] += (1/cost)
        if not curr_best or curr_best[1]> cost:
            curr_best = (path,cost,dist)
        # print(vp)
    for i in range(len(delivaries)):
        for j in range(len(delivaries)):
            pheromone[i][j] = ((pheromone[i][j]*(1-evaporation_rate)) + (dispatch[i][j]) ) 
    if not Global_best or Global_best[1]>curr_best[1]:
        Global_best = curr_best
    # print("Best path: ","->".join([delivaries[i]["location"] for i in curr_best[0]]))
    # print("Distance : ",curr_best[1])
    # print("="*40)
print("Best path: ","->".join([delivaries[i]["location"] for i in Global_best[0]]))
print("Best Cost: ",Global_best[1])
print("Distance : ",Global_best[2])
end_time = time.perf_counter()
# print("ACO algorithm Time : ",end_time-start_time,"ms")
# print("V1 path: ","->".join([delivaries[i]["location"] for i in vp[0]]))
# print("V2 path: ","->".join([delivaries[i]["location"] for i in vp[1]]))
# print("V3 path: ","->".join([delivaries[i]["location"] for i in vp[2]]))
# print(distance)
# Output()
