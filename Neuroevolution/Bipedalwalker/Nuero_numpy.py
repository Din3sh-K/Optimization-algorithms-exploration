import random, math
import gymnasium as gym
import numpy as np
import copy


class NeuralNetwork:
    '''
    Input layer : 24 neurons 
    Hidden layer : 32 neurons (dont know why)
    output layer : 4 neurons (4 motors of 2 legs)
    '''

    def __init__(self):
        self.input_neurons = 24
        self.hidden1_neurons = 64
        self.hidden2_neurons = 32
        self.output_neurons = 4
        #input to hidden layer
        self.weights_input_hidden1 = np.random.uniform(-1,1,size=(self.input_neurons,self.hidden1_neurons))
        # self.weights_input_hidden1 = [[random.uniform(-1,1) for i in range(self.input_neurons)]for j in range(self.hidden1_neurons)]
        #hidden biases

        # self.hidden1_bias  = [random.uniform(-1,1) for i in range(self.hidden1_neurons)]
        self.hidden1_bias = np.random.uniform(-1,1,size=(self.hidden1_neurons))
        
        # self.hidden2_bias = [random.uniform(-1,1) for i in range(self.hidden2_neurons)]
        self.hidden2_bias = np.random.uniform(-1,1,size=(self.hidden2_neurons))
        #hidden to hidden
        # self.weights_hidden1_hidden2 = [[random.uniform(-1,1) for i in range(self.hidden1_neurons)]for j in range(self.hidden2_neurons)]
        self.weights_hidden1_hidden2 = np.random.uniform(-1,1,size=(self.hidden1_neurons,self.hidden2_neurons))
        #hidden to output layer
        # self.weights_hidden2_output = [[random.uniform(-1,1) for i in range(self.hidden2_neurons)]for j in range(self.output_neurons)]
        self.weights_hidden2_output = np.random.uniform(-1,1,size=(self.hidden2_neurons,self.output_neurons))
        #Outpu layer bias
        # self.output_bias = [random.uniform(-1,1) for i in range(self.output_neurons)]
        self.output_bias = np.random.uniform(-1,1,size=(self.output_neurons))
        self.fitness = 0
        self.score = 0
   
    def input_calc(self,obs):
        x, top, bottom = self.target_gap(obs)
        return [obs[10], x, (obs[9] - top) * 10, (obs[9] - bottom) * 10]
    def predict(self,obs):
        inputs = list(obs)
        # hidden1 = []
        # for i in range(self.hidden1_neurons):
        #     curr_weight_sum = 0
        #     for j in range(self.input_neurons):
        #         curr_weight_sum += inputs[j]*self.weights_input_hidden1[i][j]
        #     curr_weight_sum+=self.hidden1_bias[i]
        #     hidden1.append(np.tanh(curr_weight_sum))
        hidden1 = np.tanh(inputs @ self.weights_input_hidden1 + self.hidden1_bias )

        # hidden2 = []
        # for i in range(self.hidden2_neurons):
        #     curr_weight_sum = 0
        #     for j in range(self.hidden1_neurons):
        #         curr_weight_sum += hidden1[j]*self.weights_hidden1_hidden2[i][j]
        #     curr_weight_sum+=self.hidden2_bias[i]
        #     hidden2.append(self.tanh(curr_weight_sum))
        
        hidden2 = np.tanh(hidden1 @ self.weights_hidden1_hidden2  + self.hidden2_bias )


        # output = []
        # for i in range(self.output_neurons):
        #     curr_output_sum = 0
        #     for j in range(self.hidden2_neurons):
        #         curr_output_sum += hidden2[j] * self.weights_hidden2_output[i][j]
        #     curr_output_sum += self.output_bias[i]
        #     output.append(curr_output_sum)

        output = np.tanh(hidden2 @ self.weights_hidden2_output   + self.output_bias)
        # print(output)
        # print(output)
        return output

    
    def full_path(self,env,seed = None):
        
        obs,state = env.reset(seed = seed)
        fitness = 0
        steps = 0
        self.score = 0
        for i in range(1600):
            action = self.predict(obs)
            obs,reward,terminated,truncated,info = env.step(action)
            fitness += reward
            self.score += float(reward)
            fitness += 0.3*obs[2] #if obs[2] > 1e-5 else -10
            steps +=1
            if terminated or truncated:
                # fitness -= 800 if (terminated and reward < -50)   else 0
                break
        if terminated and reward > -50:
            fitness += (1600 - steps) * 0.05
        

        # fitness -=steps
        # self.score = int(reward)
        self.fitness = float(fitness)
        # print(fitness)
        return fitness

    
class Neuroevolution:
    def __init__(self,population_size,env,population=None):
        self.population_size = population_size
        if not population:
            self.population = [NeuralNetwork() for i in range(population_size)]
        else:
            self.population = population
        self.env = env
        self.sigma = 0.22
        self.gen = 0
    def crossover(self,parent1:NeuralNetwork,parent2:NeuralNetwork):
        new_gene = NeuralNetwork()

        
        # for i in range(new_gene.hidden1_neurons):
        #     for j in range(new_gene.input_neurons):
        #         if np.random.random() <0.5:
        #             new_gene.weights_input_hidden1[i][j]  = parent1.weights_input_hidden1[i][j]
        #         else:
        #             new_gene.weights_input_hidden1[i][j] = parent2.weights_input_hidden1[i][j]
        mask = np.random.random(parent1.weights_input_hidden1.shape) < 0.5
        new_gene.weights_input_hidden1 = np.where(mask, parent1.weights_input_hidden1, parent2.weights_input_hidden1)

        
        # for i in range(new_gene.hidden1_neurons):
        #     if np.random.random() <0.5:
        #         new_gene.hidden1_bias[i] = parent1.hidden1_bias[i]
        #     else:
        #         new_gene.hidden1_bias[i] = parent2.hidden1_bias[i]
        mask = np.random.random(parent1.weights_hidden1_hidden2.shape) < 0.5
        new_gene.weights_hidden1_hidden2 = np.where(mask, parent1.weights_hidden1_hidden2, parent2.weights_hidden1_hidden2)

        # for i in range(new_gene.hidden2_neurons):
        #     for j in range(new_gene.hidden1_neurons):
        #         if np.random.random() < 0.5:
        #             new_gene.weights_hidden1_hidden2[i][j] = parent1.weights_hidden1_hidden2[i][j]
        #         else:
        #             new_gene.weights_hidden1_hidden2[i][j] = parent2.weights_hidden1_hidden2[i][j]
        mask = np.random.random(parent1.weights_hidden2_output.shape) < 0.5
        new_gene.weights_hidden2_output = np.where(mask, parent1.weights_hidden2_output, parent2.weights_hidden2_output)
        
        # for i in range(new_gene.hidden2_neurons):
        #     if np.random.random() <0.5:
        #         new_gene.hidden2_bias[i] = parent1.hidden2_bias[i]
        #     else:
        #         new_gene.hidden2_bias[i] = parent2.hidden2_bias[i]
        mask = np.random.random(parent1.hidden1_bias.shape) < 0.5
        new_gene.hidden1_bias = np.where(mask, parent1.hidden1_bias, parent2.hidden1_bias)
        # for i in range(new_gene.output_neurons):
        #     for j in range(new_gene.hidden2_neurons):
        #         if np.random.random() < 0.5:
        #             new_gene.weights_hidden2_output[i][j] = parent1.weights_hidden2_output[i][j]
        #         else:
        #             new_gene.weights_hidden2_output[i][j] = parent2.weights_hidden2_output[i][j]
        mask = np.random.random(parent1.hidden2_bias.shape) < 0.5
        new_gene.hidden2_bias = np.where(mask, parent1.hidden2_bias, parent2.hidden2_bias)

        # for i in range(new_gene.output_neurons):
        #     if np.random.random() <0.5:
        #         new_gene.output_bias[i] = parent1.output_bias[i]
        #     else:
        #         new_gene.output_bias[i] = parent2.output_bias[i]
        mask = np.random.random(parent1.output_bias.shape) < 0.5
        new_gene.output_bias = np.where(mask, parent1.output_bias, parent2.output_bias)

        return new_gene
    def mutation(self,net:NeuralNetwork):
        # for i in range(net.hidden1_neurons):
        #     for j in range(net.input_neurons):
        #         if np.random.random() < 0.1:
        #             net.weights_input_hidden1[i][j] += random.gauss(0,self.sigma)
        mask = np.random.random(net.weights_input_hidden1.shape)<0.1
        noise = np.random.uniform(-self.sigma,self.sigma,size = net.weights_input_hidden1.shape)
        net.weights_input_hidden1 = np.where(mask,net.weights_input_hidden1+noise, net.weights_input_hidden1)

        # for i in range(net.hidden2_neurons):
        #     for j in range(net.hidden1_neurons):
        #         if np.random.random() < 0.1:
        #             net.weights_hidden1_hidden2[i][j] += random.gauss(0,self.sigma)
        mask = np.random.random(net.weights_hidden1_hidden2.shape) < 0.1
        noise = np.random.uniform(-self.sigma, self.sigma, size=net.weights_hidden1_hidden2.shape)
        net.weights_hidden1_hidden2 = np.where(mask, net.weights_hidden1_hidden2 + noise, net.weights_hidden1_hidden2)
        # for i in range(net.hidden1_neurons):
        #     if np.random.random() < 0.1:
        #         net.hidden1_bias[i]  += random.gauss(0,self.sigma)
        mask = np.random.random(net.weights_hidden2_output.shape) < 0.1
        noise = np.random.uniform(-self.sigma, self.sigma, size=net.weights_hidden2_output.shape)
        net.weights_hidden2_output = np.where(mask, net.weights_hidden2_output + noise, net.weights_hidden2_output)
        # for i in range(net.hidden2_neurons):
        #     if np.random.random() < 0.1:
        #         net.hidden2_bias[i]  += random.gauss(0,self.sigma)
        mask = np.random.random(net.hidden1_bias.shape) < 0.1
        noise = np.random.uniform(-self.sigma, self.sigma, size=net.hidden1_bias.shape)
        net.hidden1_bias = np.where(mask, net.hidden1_bias + noise, net.hidden1_bias)
        
        # for i in range(net.output_neurons):
        #     for j in range(net.hidden2_neurons):
        #         if np.random.random() < 0.1:
        #             net.weights_hidden2_output[i][j]  += random.gauss(0,self.sigma)
        mask = np.random.random(net.hidden2_bias.shape) < 0.1
        noise = np.random.uniform(-self.sigma, self.sigma, size=net.hidden2_bias.shape)
        net.hidden2_bias = np.where(mask, net.hidden2_bias + noise, net.hidden2_bias)

        # for i in range(net.output_neurons):
        #     if np.random.random() < 0.1:
        #         net.output_bias[i] += random.gauss(0,self.sigma)
        mask = np.random.random(net.output_bias.shape) < 0.1
        noise = np.random.uniform(-self.sigma, self.sigma, size=net.output_bias.shape)
        net.output_bias = np.where(mask, net.output_bias + noise, net.output_bias)

        return net

    def fitness(self, network: NeuralNetwork,seed = None):
        return network.full_path(self.env,seed)    

    def select_parent(self,weight,ranked)->NeuralNetwork:
        return max(random.sample(ranked,3),key = lambda x:x.fitness)
        
    def selection(self,seed = None)->NeuralNetwork:
        
        # print(seed)

        for i in self.population:
            fitness_sum = 0
            for j in seed:
                fitness_sum += self.fitness(i,j)
            i.fitness = fitness_sum
            
        ranked = sorted(self.population,key = lambda x: -x.fitness)
        weights = [i.fitness for i in ranked]
        # print(len(weights),len(self.population))
        new_pop = ranked[:5]
        for j in range(self.population_size-15):
            # parent1 = self.select_parent(weights,ranked)
            # parent2 = self.select_parent(weights,ranked)
            # child = self.crossover(parent1,parent2)
            child = copy.deepcopy(self.select_parent(weights,ranked))
            child = self.mutation(child)
            new_pop.append(child)
        for j in range(10):
            new_pop.append(NeuralNetwork())
        self.population = new_pop[:]
        self.gen += 1
        self.sigma = max(0.05, 0.2 * 0.99 ** self.gen)
        return ranked[0],ranked
    
