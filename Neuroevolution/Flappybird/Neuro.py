import random, math
import flappy_bird_gymnasium
import gymnasium as gym
import numpy as np


# start = [0,0]
# goal = [len(grid)-1,len(grid[0])-1]



class NeuralNetwork:
    '''
    Input layer : 4 neurons 
    Hidden layer : 4 neurons (dont know why)
    output layer : 1 neurons (up,left,right,down)
    '''

    def __init__(self):
        self.input_neurons = 4
        self.hidden_neurons = 4
        self.output_neurons = 1
        #input to hidden layer
        self.weights_input_hidden = [[random.uniform(-1,1) for i in range(self.input_neurons)]for j in range(self.hidden_neurons)]
        #hidden biases
        self.hidden_bias  = [random.uniform(-1,1) for i in range(self.hidden_neurons)]
        #hidden to output layer
        self.weights_hidden_output = [[random.uniform(-1,1) for i in range(self.hidden_neurons)]for j in range(self.output_neurons)]
        #Outpu layer bias
        self.output_bias = [random.uniform(-1,1) for i in range(self.output_neurons)]
        self.fitness = None
        self.score = None
    def sigmoid(self,n):
        return 1/(1+np.exp(-n))
    def tanh(self,n):
        e_x = np.exp(n)
        e__x = np.exp(-n)
        return (e_x - e__x)/(e_x + e__x)
    def target_gap(self,obs):
        for k in (0, 3, 6):
            if obs[k] > 0.02:
                return obs[k], obs[k + 1], obs[k + 2]
        return 1.0, 0.0, 1.0
    def input_calc(self,obs):
        x, top, bottom = self.target_gap(obs)
        return [obs[10], x, (obs[9] - top) * 10, (obs[9] - bottom) * 10]
    def predict(self,obs):
        inputs = self.input_calc(obs)
        hidden = []
        # print(*self.weights_input_hidden,sep = '\n')
        # print(self.weights_hidden_output)
        for i in range(self.hidden_neurons):
            curr_weight_sum = 0
            for j in range(self.input_neurons):
                curr_weight_sum += inputs[j]*self.weights_input_hidden[i][j]
            curr_weight_sum+=self.hidden_bias[i]
            hidden.append(self.tanh(curr_weight_sum))
        output = []
        for i in range(self.output_neurons):
            curr_output_sum = 0
            for j in range(self.hidden_neurons):
                curr_output_sum += hidden[j] * self.weights_hidden_output[i][j]
            curr_output_sum += self.output_bias[i]
            output.append(curr_output_sum)
        # print(output)
        return 1 if self.sigmoid(output[0])>0.5 else 0

    
    def full_path(self,env,seed = None):
        
        obs,state = env.reset(seed = seed)
        fitness = 0
        while True:
            action = self.predict(obs)
            obs,reward,terminated,state,info = env.step(action)
            fitness += reward
            if terminated or info['score'] >=20:
                break
        self.score = info['score']
        self.fitness =fitness+(self.score*100)
        return self.fitness

    
class Neuroevolution:
    def __init__(self,population_size,env):
        self.population_size = population_size
        self.population = [NeuralNetwork() for i in range(population_size)]
        self.env = env
    def crossover(self,parent1:NeuralNetwork,parent2:NeuralNetwork):
        new_gene = NeuralNetwork()

        #input - hidden weights
        for i in range(new_gene.hidden_neurons):
            for j in range(new_gene.input_neurons):
                if random.random() <0.5:
                    new_gene.weights_input_hidden[i][j]  = parent1.weights_input_hidden[i][j]
                else:
                    new_gene.weights_input_hidden[i][j] = parent2.weights_input_hidden[i][j]

        #Hidden bias
        for i in range(new_gene.hidden_neurons):
            if random.random() <0.5:
                new_gene.hidden_bias[i] = parent1.hidden_bias[i]
            else:
                new_gene.hidden_bias[i] = parent2.hidden_bias[i]

        # hidden - output neurons
        for i in range(new_gene.output_neurons):
            for j in range(new_gene.hidden_neurons):
                if random.random() < 0.5:
                    new_gene.weights_hidden_output[i][j] = parent1.weights_hidden_output[i][j]
                else:
                    new_gene.weights_hidden_output[i][j] = parent2.weights_hidden_output[i][j]

        #Output bias
        for i in range(new_gene.output_neurons):
            if random.random() <0.5:
                new_gene.output_bias[i] = parent1.output_bias[i]
            else:
                new_gene.output_bias[i] = parent2.output_bias[i]
        return new_gene
    def mutation(self,net:NeuralNetwork):
        for i in range(net.hidden_neurons):
            for j in range(net.input_neurons):
                if random.random() < 0.1:
                    net.weights_input_hidden[i][j] += random.gauss(0,0.2)
        for i in range(net.hidden_neurons):
            if random.random() < 0.1:
                net.hidden_bias[i]  += random.gauss(0,0.2)

        
        for i in range(net.output_neurons):
            for j in range(net.hidden_neurons):
                if random.random() < 0.1:
                    net.weights_hidden_output[i][j]  += random.gauss(0,0.2)

        for i in range(net.output_neurons):
            if random.random() < 0.1:
                net.output_bias[i] += random.gauss(0,0.2)
        return net


    def fitness(self, network: NeuralNetwork,seed = None):
        return network.full_path(self.env,seed)    # average, so the score doesn't depend on set size

    def select_parent(self):
        temp = []
        parent = None
        m = -9999
        for i in range(5):
            curr = random.choice(self.population)
            fit = curr.fitness
            if fit> m:
                parent = curr
                m = fit
        return parent
       
        
    def selection(self,seed = None)->NeuralNetwork:
        for i in self.population:
            
            self.fitness(i,seed)
           
        ranked = sorted(self.population,key = lambda x: -x.fitness)
        
        new_pop = ranked[:5]
        for j in range(self.population_size-5):
            parent1 = self.select_parent()
            parent2 = self.select_parent()
            child = self.crossover(parent1,parent2)
            child = self.mutation(child)
            new_pop.append(child)
        self.population = new_pop[:]
        return ranked[0]
    
    
        

