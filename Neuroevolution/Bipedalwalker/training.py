
import gymnasium as gym
from Neuro import Neuroevolution
import json
import random
env = gym.make("BipedalWalker-v3",hardcore = False,render_mode = None)
org = Neuroevolution(50,env) 
seed = []
# # seed.append(0)
# for i in range(3):
#     # print(type(seed))
#     seed.append(random.randint(42,500))
for i in range(500):
    
    best = org.selection([42])
    dic = {}
    dic["weights_input_hidden1"] = best.weights_input_hidden1
    dic["weights_hidden1_hidden2"] = best.weights_hidden1_hidden2
    dic["weights_hidden2_output"] = best.weights_hidden2_output
    dic["hidden2_bias"] = best.hidden2_bias
    dic["hidden1_bias"] = best.hidden1_bias
    dic["output_bias"] = best.output_bias
    dic["score"] = best.score
    dic['fitness'] = int(best.fitness)
    with open("Best_weight1.json",'w') as f:
        json.dump(dic,f)

    print(f"Generation {i+1}: {best.fitness}\t score : {best.score}")


    