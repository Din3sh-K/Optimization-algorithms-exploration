# import flappy_bird_gymnasium
import gymnasium as gym
from Neuro import Neuroevolution
import json
env = gym.make("BipedalWalker-v3", render_mode = None,use_lidar = False)
org = Neuroevolution(50,env) 
for i in range(100):
    
    best = org.selection(42)
    dic = {}
    dic["weights_input_hidden"] = best.weights_input_hidden
    dic["weights_hidden_output"] = best.weights_hidden_output
    dic["hidden_bias"] = best.hidden_bias
    dic["output_bias"] = best.output_bias
    with open("Best_weight.json",'w') as f:
        json.dump(dic,f)

    print(f"Generation {i+1}: {best.fitness} , {best.score}")


    