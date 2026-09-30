import random
import matplotlib.pyplot as plt
import time
import googlemaps
gmaps = googlemaps.Client(key='YOUR_API_KEY')
dir = gmaps.directions("Avadi","Ambattur",mode = "driving")
print(dir)
class Delivery:
    def __init__(self,id,location,coordinates,deadline,weight):
        self.id = id
        self.location = location
        self.coordinates = coordinates
        self.deadline = deadline
        self.weight = weight
class Ant:
    def __init__(self,vehicles):
        self.path = [[0] for i in range(len(vehicles))]
        self.weights = [0]*len(vehicles)
        self.penalty = [0]*len(vehicles)
        self.dist = [0]*len(vehicles)
    def calculate_dispatch(self,vehicles,deliveries,distance):
        total_cost = 0
        dispatch = [[[0 for i in range(len(deliveries))] for j in range(len(deliveries))]for _ in range(len(vehicles))]
        for vid in range(len(vehicles)):
            
            self.dist[vid] += distance[self.path[vid][-1]][0]
            self.path[vid].append(0)
            cost = self.dist[vid] + (max(self.weights[vid]-vehicles[vid].weight,0)**2)*15 + (self.penalty[vid]**2)*15
            for node in range(1,len(self.path[vid])):   
                pr = self.path[vid][node-1]
                cu = self.path[vid][node]
                # print(pr,cu)
                dispatch[vid][pr][cu] = 0 if cost == 0 else (1/cost)
            total_cost+=cost
        return dispatch,total_cost
class Vehicle:
    def __init__(self,id,name,weight):
        self.id = id
        self.name = name
        self.weight = weight
class Antcolony:
    def __init__(self):
        self.deliveries = []
        self.vehicles = []
        self.alpha = 1
        self.beta = 2
        self.evaporation_rate = 0.2
        self.pheromone = None
        self.distance = None
    def calculate_distance(self):
        self.distance =  [[0 for i in range(len(self.deliveries))] for j in range(len(self.deliveries))]
        for i in range(len(self.deliveries)):
            for j in range(len(self.deliveries)):
                x1,y1 = self.deliveries[i].coordinates
                x2,y2 = self.deliveries[j].coordinates
                dist = ((x1-x2)**2 + (y1-y2)**2)**0.5
                self.distance[i][j] = dist
    def calculate_probability(self,vp,visited,weights,dist):
        scores = []
        chce = []
        for i in range(len(self.vehicles)):
            curr = vp[i][-1]
            for j in range(len(self.deliveries)):
                if j in visited:
                    continue
                tau = self.pheromone[i][curr][j]
                distance_heur = 1/(self.distance[curr][j])
                weights_heur = 1/(1+max(0,weights[i]+self.deliveries[j].weight - self.vehicles[i].weight))
                deadline_heur = 1/(1+max(0,dist[i] + self.distance[curr][j] - self.deliveries[j].deadline ))
                # eta = self.distance[curr][j] + max(0,weights[i]+self.deliveries[j].weight - self.vehicles[i].weight)*15 + max(0,dist[i] + self.distance[curr][j] - self.deliveries[j].deadline )*15
                eta = distance_heur * weights_heur * deadline_heur
                score = (tau**self.alpha)*(eta**self.beta)
                chce.append((i,j))
                scores.append(score)
        return random.choice(chce) if random.random()<0.01 else random.choices(chce,weights=scores,k = 1)[0] # Exploration to prevent local optimal solution
      
    def intialise_pheromone(self):
        self.pheromone = [[[1 for k in range(len(self.deliveries))]for j in range(len(self.deliveries))]for i in range(len(self.vehicles))]
    def Generate(self):
        Global_best = None
        costs= []
        for _ in range(300):
            curr_best = None
            for i in range(100):
                # vp = [[0] for i in range(len(self.vehicles))]
                # weights = [0]*len(self.vehicles)
                # dist = [0]*len(self.vehicles)
                # penalty = [0]*len(self.vehicles)
                
                ant = Ant(self.vehicles)
                visited = set()
                visited.add(0)
                curr = 0
                while len(visited) != len(self.deliveries):
                    veh_id,nxt = self.calculate_probability(ant.path,visited,ant.weights,ant.dist)
                    curr = ant.path[veh_id][-1]
                    visited.add(nxt)
                    ant.path[veh_id].append(nxt) 
                    ant.dist[veh_id] += self.distance[curr][nxt]
                    ant.weights[veh_id] += self.deliveries[nxt].weight
                    ant.penalty[veh_id] += max(0,ant.dist[veh_id] - self.deliveries[nxt].deadline) 
                dispatch,total_cost = ant.calculate_dispatch(self.vehicles,self.deliveries,self.distance)
                if not curr_best or curr_best[1] > total_cost:
                    curr_best = (ant.path,total_cost,sum(ant.dist),dispatch)
            if not Global_best or Global_best[1]>curr_best[1]:
                Global_best = curr_best 
            #Pheromone updation
            for vid in range(len(self.vehicles)):
                for r in range(len(self.deliveries)):
                    for c in range(len(self.deliveries)):
                        self.pheromone[vid][r][c] = ((self.pheromone[vid][r][c]*(1-self.evaporation_rate)) + (Global_best[3][vid][r][c]) )
            
            costs.append(Global_best[1])
            # print("Iteration ",_,"complete")
        print("Gloabal Best Cost : ",Global_best[1])
        print("Global Best Dist :",Global_best[2])
        for i in range(len(Global_best[0])):
            print("Vehicle no :",i,"path :","->".join([self.deliveries[j].location for j in Global_best[0][i]]))
        # plt.plot(costs)
        # plt.show()
        
ACO = Antcolony()
# ============================================================

# ADD DELIVERIES

# ============================================================

ACO.deliveries.append(
Delivery(0, "Warehouse", (50, 50), 0, 0)
)

ACO.deliveries.append(
Delivery(1, "D1", (12, 18), 110, 8)
)

ACO.deliveries.append(
Delivery(2, "D2", (18, 42), 145, 12)
)

ACO.deliveries.append(
Delivery(3, "D3", (22, 78), 220, 6)
)

ACO.deliveries.append(
Delivery(4, "D4", (30, 15), 95, 10)
)

ACO.deliveries.append(
Delivery(5, "D5", (35, 28), 130, 7)
)

ACO.deliveries.append(
Delivery(6, "D6", (40, 82), 250, 15)
)

ACO.deliveries.append(
Delivery(7, "D7", (48, 12), 100, 9)
)

ACO.deliveries.append(
Delivery(8, "D8", (55, 25), 120, 11)
)

ACO.deliveries.append(
Delivery(9, "D9", (62, 18), 115, 8)
)

ACO.deliveries.append(
Delivery(10, "D10", (75, 30), 170, 14)
)

ACO.deliveries.append(
Delivery(11, "D11", (85, 20), 210, 10)
)

ACO.deliveries.append(
Delivery(12, "D12", (90, 45), 240, 12)
)

ACO.deliveries.append(
Delivery(13, "D13", (78, 55), 190, 7)
)

ACO.deliveries.append(
Delivery(14, "D14", (68, 68), 200, 13)
)

ACO.deliveries.append(
Delivery(15, "D15", (55, 72), 180, 9)
)

ACO.deliveries.append(
Delivery(16, "D16", (42, 65), 160, 6)
)

ACO.deliveries.append(
Delivery(17, "D17", (30, 58), 150, 11)
)

ACO.deliveries.append(
Delivery(18, "D18", (20, 52), 170, 8)
)

ACO.deliveries.append(
Delivery(19, "D19", (15, 35), 130, 10)
)

ACO.deliveries.append(
Delivery(20, "D20", (25, 25), 120, 5)
)

ACO.deliveries.append(
Delivery(21, "D21", (10, 60), 210, 15)
)

ACO.deliveries.append(
Delivery(22, "D22", (28, 88), 260, 12)
)

ACO.deliveries.append(
Delivery(23, "D23", (45, 92), 280, 9)
)

ACO.deliveries.append(
Delivery(24, "D24", (65, 90), 270, 14)
)

ACO.deliveries.append(
Delivery(25, "D25", (82, 82), 290, 8)
)

ACO.deliveries.append(
Delivery(26, "D26", (95, 70), 300, 10)
)

ACO.deliveries.append(
Delivery(27, "D27", (88, 60), 260, 7)
)

ACO.deliveries.append(
Delivery(28, "D28", (72, 42), 190, 11)
)

ACO.deliveries.append(
Delivery(29, "D29", (60, 38), 150, 6)
)

ACO.deliveries.append(
Delivery(30, "D30", (45, 40), 120, 13)
)

# ============================================================

# ADD VEHICLES

# ============================================================

ACO.vehicles.append(
Vehicle(0, "V1", 100)
)

ACO.vehicles.append(
Vehicle(1, "V2", 100)
)

ACO.vehicles.append(
Vehicle(2, "V3", 100)
)

ACO.vehicles.append(
Vehicle(3, "V4", 100)
)

# ============================================================

# CALCULATE DISTANCES

# ============================================================

ACO.calculate_distance()

ACO.intialise_pheromone()
start = time.perf_counter()
ACO.Generate()
print(time.perf_counter() - start)

