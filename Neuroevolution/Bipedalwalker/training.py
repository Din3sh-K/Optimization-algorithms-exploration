
import gymnasium as gym
import numpy as np
from Nuero_numpy import NeuralNetwork, Neuroevolution
import json
import random
env = gym.make("BipedalWalker-v3",hardcore = False,render_mode = None)

seed = []
# # seed.append(0)
# for i in range(3):
#     # print(type(seed))
#     seed.append(random.randint(42,500))
file = {}
with open("Curr_population.json",'r') as f:
    file = json.load(f)

old_pop = []
for i in range(150):
    weights = file[str(i)]
    net = NeuralNetwork()
    net.weights_input_hidden1 = np.array(weights["weights_input_hidden1"])
    net.weights_hidden1_hidden2 = np.array(weights["weights_hidden1_hidden2"])
    net.hidden1_bias = np.array(weights["hidden1_bias"])
    net.hidden2_bias = np.array(weights["hidden2_bias"])
    net.weights_hidden2_output = np.array(weights["weights_hidden2_output"])
    net.output_bias = np.array(weights["output_bias"]) 
    net.score = weights['score']
    net.fitness = weights['fitness']
    old_pop.append(net)
org = Neuroevolution(150,env,population=old_pop) 
pop = {}
for j in range(1000):
    best,population = org.selection([42])
    dic = {}
    dic["weights_input_hidden1"] = best.weights_input_hidden1.tolist()
    dic["weights_hidden1_hidden2"] = best.weights_hidden1_hidden2.tolist()
    dic["weights_hidden2_output"] = best.weights_hidden2_output.tolist()
    dic["hidden2_bias"] = best.hidden2_bias.tolist()
    dic["hidden1_bias"] = best.hidden1_bias.tolist()
    dic["output_bias"] = best.output_bias.tolist()
    dic["score"] = best.score
    dic['fitness'] = best.fitness
    for i in range(org.population_size):
        pop[i] = {}
        pop[i]["weights_input_hidden1"] = population[i].weights_input_hidden1.tolist()
        pop[i]["weights_hidden1_hidden2"] = population[i].weights_hidden1_hidden2.tolist()
        pop[i]["weights_hidden2_output"] = population[i].weights_hidden2_output.tolist()
        pop[i]["hidden2_bias"] = population[i].hidden2_bias.tolist()
        pop[i]["hidden1_bias"] = population[i].hidden1_bias.tolist()
        pop[i]["output_bias"] = population[i].output_bias.tolist()
        pop[i]["score"] = population[i].score
        pop[i]['fitness'] = population[i].fitness



    with open("Best_weight1.json",'w') as f:
        json.dump(dic,f)
    with open("Curr_population.json","w") as f:
        json.dump(pop,f)
    print(f"Generation {j+1}: {best.fitness}\t score : {best.score}")


    