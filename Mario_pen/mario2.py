import gym_super_mario_bros
import gymnasium as gym
from nes_py.wrappers import JoypadSpace
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT
import random
import time
import cv2
import json
class GA:
    
    population_size = 50
    def __init__(self):
        self.chromosomes = []
    def create_population(self):
        for i in range(self.population_size):
            self.chromosome_generator()

    def chromosome_generator(self):
        temp = chromosome()
        length = int(random.randint(2000,2500))
        i = 0
        # for i in range(length):
        # print
        while i<length:
            dur = random.randint(4,7)
            if random.random()<0.25:
                dur = 1
            curr_move = [random.randint(1,env.action_space.n-1)]*dur
            # print(curr_move)
            for j in curr_move:
                temp.genes.append(j)
            # print("Genes:" ,temp.genes)
            i+=dur
        
        # print(length)
        self.chromosomes.append(temp)
    def selection(self):
        # pop_pool = []
        new_pop = []
        ranker = []
        avg = 0
        t = 0
        for i in self.chromosomes:
            res =i.fitness_calculation()
            ranker.append((i,res[0],res[1]))
            avg += res[0]
        print("Average: ",avg/self.population_size)
        ranker = sorted(ranker,key = lambda x:-x[1])
        best = ranker[0]
        for i in range(5):
            new_pop.append(ranker[i][0])
#-----------------------------------Probability based selection ---------------------------------------------------

        # for i in ranker:
        #     pop_pool.extend([i[0]]*(i[1]//10))
        # for i in range(self.population_size-5):
        #     p1 = random.choice(pop_pool)
        #     p2 = random.choice(pop_pool)
        #     child = p1.crossover(p2)
        #     child.mutation()
        #     new_pop.append(child)
#-----------------------------------Tournament selection ----------------------------------------------------------------
        tournament_size = 5
        for i in range(self.population_size-5):
            tourn = random.sample(ranker,tournament_size)
            p1 = max(tourn,key= lambda x:x[1])
            tourn = random.sample(ranker,tournament_size)
            p2 = max(tourn,key = lambda x:x[1])
            child = p1[0].crossover(p2[0])
            child.mutation()
            new_pop.append(child)
        self.chromosomes = new_pop[:]
        return best,best[2]



class chromosome:
    mutation_rate = 0.01
    def __init__(self):
        self.genes = []
    
    def fitness_calculation(self):
        state,info = env.reset()
        fitness = 0
        # print(self.genes)
        window_size = 30
        # same_place_error = 0
        window = []
        stag = 0
        # ma = 10000
        
        for i in self.genes:
            state,reward,terminated,truncated,info = env.step(i)
            if len(window)<window_size:
                window.append(info["progress"])
            else:
                if window[-1] - window[0]<3:
                    stag += 5
                window = window[1:]+[info["progress"]]
                
            
            fitness = max(fitness,info["progress"])
            
            
            if terminated or truncated:
                fitness *=0.5 if terminated else 1
                break
        # print(window)
        fitness += 1000 if info["flag_get"] else 0
        fitness -= stag
        return int(fitness),info["flag_get"]
    def mutation(self):
        for i in range(len(self.genes)):
            c = random.random()
            if c<=self.mutation_rate:
                # t = random.randint(0,len(self.genes)-1)
                self.genes[i] = random.randint(1,env.action_space.n-1)

    def crossover(self,c2):
        ind = random.randint(0,min(len(self.genes),len(c2.genes))-1)
        child = chromosome()
        child.genes = self.genes[:ind] + c2.genes[ind:]
        return child

env = gym_super_mario_bros.make("SuperMarioBros-1-2-v0")
env = JoypadSpace(env, SIMPLE_MOVEMENT)
def save(ga,j):
    pop = [i.genes for i in ga.chromosomes]
    with open("population.txt","w") as f:
        json.dump((pop,j),f)
def load(ga):
    with open("population.txt","r") as f:
        chromosomes,ind = json.load(f)
    for i in chromosomes:
        chrom = chromosome()
        chrom.genes = i
        ga.chromosomes.append(chrom)

    return ind
def generation_data(s):
    with open("generations.txt","a") as f:
        json.dump(s,f)
state, info = env.reset()
ga = GA()
try:
    ind = load(ga)
except FileNotFoundError:
    ga.create_population()
    save(ga,0)
    ind = 0

cur = time.perf_counter()
while 1:
    
    curr = ga.selection()
    # print(len(ga.chromosomes))
#     state, info = env.reset()
#     for i in curr[0][0].genes:
# # Random Mario action
#         action = i

#         # Take action
#         state, reward, terminated, truncated, info = env.step(action)

#         # Convert RGB -> BGR because OpenCV uses BGR
#         frame = cv2.cvtColor(state, cv2.COLOR_RGB2BGR)

#         # Make the small NES screen bigger
#         frame = cv2.resize(frame, (768, 720), interpolation=cv2.INTER_NEAREST)

#         # Display
#         cv2.imshow("Super Mario Bros", frame)

#         # Press Q to quit
#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             break

#         # Restart after death/end
#         if terminated or truncated:
#             break
    print("Generation: ",ind,curr[0][1],curr[1])
    generation_data(f"Generation: {ind}  Fitness: {curr[0][1]}  Win: {True if curr[1] else False} \n")
    print(f"Time taken: {time.perf_counter()-cur:.2f}")
    cur = time.perf_counter()
    ind +=1
    save(ga,ind)
    
    if curr[1]:
        break
env.close()

    


