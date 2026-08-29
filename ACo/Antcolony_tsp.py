
import random
length = 2
alpha = 2
beta = 1
distance = [
    [0,  12, 10, 19,  8, 14, 20, 16],
    [12, 0,  7,  8, 15, 11, 18, 13],
    [10, 7,  0,  6, 12,  9, 17, 14],
    [19, 8,  6,  0, 10, 13, 15, 11],
    [8,  15, 12, 10, 0,  7,  9, 14],
    [14, 11, 9,  13, 7,  0,  8, 10],
    [20, 18, 17, 15, 9,  8,  0,  6],
    [16, 13, 14, 11, 14, 10, 6,  0]
]
pheromone = [[0 if i==j else 1 for j in range(len(distance[0])) ]for i in range(len(distance))]

adj = [[] for i in range(len(distance))]
for i in range(len(distance)):
    adj[i] = []
    for j in range(len(distance[0])):
        if distance[i][j] !=0:
            adj[i].append(j)

choices = [i for i in range(len(distance))]
evaporation_rate = 0.2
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

#print(prob(0,[]))
# visited = []
GB = None
for i in range(10):
    deposit = [[0]*len(pheromone[0]) for i in range(len(pheromone))]
    curr_best = None
    for i in range(100):
        path = [0]
        visited = set()
        visited.add(0)
        curr = 0
        dist = 0
        while 1:
            weights = prob(curr,visited)
            if sum(weights) ==0:
                break
            next = random.choices(choices,weights,k = 1)[0]
            dist += distance[curr][next]
            path.append(next)
            visited.add(next)
            curr = next
        dist += distance[path[-1]][0]
        path.append(0)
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
    # print("Global Best Path : ",GB[0])
    print("Global Best dist : ",GB[1])
    # print("Curr best path : ",curr_best[0])
    print("Curr best dist : ",curr_best[1])
    print("BEST Path : ",GB[0])
    # for i in pheromone:
    #     print(*i)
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
BF = brute_force_tsp(distance)
print("Brute force BEST Path: ",BF[0])
print("Brute force BEST Cost: ",BF[1])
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