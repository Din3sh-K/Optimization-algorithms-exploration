import random
class GA:
    
    totalPopulation = 150
    pop = []
    mating_pool = []
    def __init__(self,target):
        self.target = target
    def create_population(self):
        for i in range(self.totalPopulation):
            self.pop.append(DNA(self.target))
        for i in self.pop:
            print(i.gene)
    def selection(self):
        ranker = []
        for i in self.pop:
            ranker.append((i,i.calculate_fitness()))
        ranker = sorted(ranker,key = lambda x: -x[1])
        for i in ranker[:len(ranker)//2]:
            for j in range(int(i[1]*100)):
                self.mating_pool.append(i[0])
        for i in range(self.totalPopulation):
            p1 = random.choice(self.mating_pool)
            p2 = random.choice(self.mating_pool)

            self.pop[i] = p1.crossover(p2)
            self.pop[i].mutation()
            # print(len(self.mating_pool))
        self.mating_pool = []
        

class DNA():
    vocab = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ @.")
    mutation_rate = 0.001
    def __init__(self,target):
        self.target = target
        self.gene = [random.choice(self.vocab) for i in range(len(target))]
    def calculate_fitness(self):
        return sum([abs(ord(self.target[i]) - ord(self.gene[i])) == 0 for i in range(len(self.target)) ])/len(self.target)
    def mutation(self):
        for i in range(len(self.gene)):
            ind = random.random()
            # print(ind)
            if ind<self.mutation_rate:
                self.gene[i] = random.choice(self.vocab)
            
    def crossover(self,p1):
        ch = DNA(self.target)
        mp = random.randint(0,len(self.gene))
        ch.gene = self.gene[:mp]+ p1.gene[mp:]
        return ch



alg = GA(input("Enter the string:").strip())
alg.create_population()
alg.selection()
i = 0
while True:
    alg.selection()

    print("Generation ",i,":",''.join(alg.pop[0].gene))
    if alg.target == ''.join(alg.pop[0].gene):
        break
    i+=1
# for i in alg.pop:
#     print(''.join(i.gene))