
import gymnasium as gym
from Nuero_numpy import NeuralNetwork, Neuroevolution
import json
import random
env = gym.make("BipedalWalker-v3",hardcore = True,render_mode = None)
org = Neuroevolution(150,env) 
seed = []
# # seed.append(0)
# for i in range(3):
#     # print(type(seed))
#     seed.append(random.randint(42,500))
for i in range(1000):
    
    best = org.selection([42])
    dic = {}
    dic["weights_input_hidden1"] = best.weights_input_hidden1.tolist()
    dic["weights_hidden1_hidden2"] = best.weights_hidden1_hidden2.tolist()
    dic["weights_hidden2_output"] = best.weights_hidden2_output.tolist()
    dic["hidden2_bias"] = best.hidden2_bias.tolist()
    dic["hidden1_bias"] = best.hidden1_bias.tolist()
    dic["output_bias"] = best.output_bias.tolist()
    dic["score"] = best.score
    dic['fitness'] = best.fitness

    with open("Best_weight1.json",'w') as f:
        json.dump(dic,f)

    print(f"Generation {i+1}: {best.fitness}\t score : {best.score}")


    