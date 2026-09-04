import random
import matplotlib.pyplot as plt
import time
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
        for _ in range(800):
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


# ============================================================
# ADD VEHICLES
# ============================================================

ACO.vehicles.append(
    Vehicle(0, "V1", 40)
)

ACO.vehicles.append(
    Vehicle(1, "V2", 50)
)

ACO.vehicles.append(
    Vehicle(2, "V3", 30)
)
ACO.calculate_distance()


ACO.intialise_pheromone()
start = time.perf_counter()
ACO.Generate()
print(time.perf_counter() - start)

