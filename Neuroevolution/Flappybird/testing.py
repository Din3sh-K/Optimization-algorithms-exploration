import flappy_bird_gymnasium
import gymnasium as gym
from Neuro import NeuralNetwork,Neuroevolution
import json

env = gym.make("FlappyBird-v0",render_mode = "human",use_lidar = False)
obs,state = env.reset()
with open("Best_weight.json",'r') as fp:
    weights = json.load(fp)
net = NeuralNetwork()

net.weights_input_hidden = weights["weights_input_hidden"]
net.hidden_bias = weights["hidden_bias"]
net.weights_hidden_output = weights["weights_hidden_output"]
net.output_bias = weights["output_bias"]
obs,_ = env.reset()
while True:
    
    action = net.predict(obs)
    obs,reward,terminated,state,info = env.step(action)
    print(info)
    
    if terminated:
        break
