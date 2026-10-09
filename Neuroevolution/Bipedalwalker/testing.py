import flappy_bird_gymnasium
import gymnasium as gym
from Neuro import NeuralNetwork,Neuroevolution
import json

env = gym.make("BipedalWalker-v3",hardcore = True,render_mode = "human")
obs,state = env.reset()
with open("Best_weight.json",'r') as fp:
    weights = json.load(fp)
net = NeuralNetwork()

net.weights_input_hidden1 = weights["weights_input_hidden1"]
net.weights_hidden1_hidden2 = weights["weights_hidden1_hidden2"]
net.hidden1_bias = weights["hidden1_bias"]
net.hidden2_bias = weights["hidden2_bias"]
net.weights_hidden2_output = weights["weights_hidden2_output"]
net.output_bias = weights["output_bias"]
obs,_ = env.reset()
while True:
    
    action = net.predict(obs)
    obs,reward,terminated,state,info = env.step(action)
    print(info)
    
    if terminated:
        break
