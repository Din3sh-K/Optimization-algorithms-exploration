import flappy_bird_gymnasium
import gymnasium as gym
from Neuro import Neuroevolution
import json
env = gym.make("BipedalWalker-v3",render_mode = None)
org = Neuroevolution(50,env) 
for i in range(100):
    
    best = org.selection(42)
    dic = {}
    dic["weights_input_hidden1"] = best.weights_input_hidden1
    dic["weights_hidden1_hidden2"] = best.weights_hidden1_hidden2
    dic["weights_hidden2_output"] = best.weights_hidden2_output
    dic["hidden2_bias"] = best.hidden2_bias
    dic["hidden1_bias"] = best.hidden1_bias
    dic["output_bias"] = best.output_bias
    with open("Best_weight.json",'w') as f:
        json.dump(dic,f)

    print(f"Generation {i+1}: {best.fitness}")


    