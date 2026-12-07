import gymnasium as gym
from Nuero_numpy import NeuralNetwork,Neuroevolution
# from Neuro import NeuralNetwork,Neuroevolution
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
# net.weights_input_hidden1 = (weights["weights_input_hidden1"])
# net.weights_hidden1_hidden2 = (weights["weights_hidden1_hidden2"])
# net.hidden1_bias = (weights["hidden1_bias"])
# net.hidden2_bias = (weights["hidden2_bias"])
# net.weights_hidden2_output = (weights["weights_hidden2_output"])
# net.output_bias = (weights["output_bias"])
net.score = weights['score']
net.fitness = weights['fitness']
obs,_ = env.reset()
fitness = 0
print("Score = ",net.score)
print("Fitness = ",net.fitness)
for i in range(1600):
    
    action = net.predict(obs)
    print(abs(obs[2])> 1e-5)
    obs,reward,terminated,truncated,info = env.step(action)
    start_x = env.unwrapped.hull.position.x 
    print(start_x)
    # obs,reward,terminated,truncated,info = env.step(action)
    fitness += reward
    
    fitness += 0.3*obs[2] if abs(obs[2]) > 1e-5 else -10
    if terminated or truncated:
        # fitness -= 800 if terminated else 0
        break
    
    if terminated:
        break
print(fitness)
