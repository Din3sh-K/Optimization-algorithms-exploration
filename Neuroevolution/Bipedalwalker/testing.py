import gymnasium as gym
from Neuro import NeuralNetwork,Neuroevolution
import json,numpy as np

env = gym.make("BipedalWalker-v3",hardcore = True,render_mode = "human")
obs,state = env.reset(seed = 42)
with open("Best_weight1.json",'r') as fp:
    weights = json.load(fp)
net = NeuralNetwork()

net.weights_input_hidden1 = np.array(weights["weights_input_hidden1"])
net.weights_hidden1_hidden2 = np.array(weights["weights_hidden1_hidden2"])
net.hidden1_bias = np.array(weights["hidden1_bias"])
net.hidden2_bias = np.array(weights["hidden2_bias"])
net.weights_hidden2_output = np.array(weights["weights_hidden2_output"])
net.output_bias = np.array(weights["output_bias"])
net.score = weights['score']
net.fitness = weights['fitness']
obs,_ = env.reset()
sum = 0
print("Score = ",net.score)
print("Fitness = ",net.fitness)
for i in range(1600):
    
    action = net.predict(obs)
    obs,reward,terminated,state,info = env.step(action)
    sum += reward
    if terminated:
        break
print(sum)
