import gymnasium
	
env = gymnasium.make("BipedalWalker-v3",render_mode = "human")
env.reset()
while True:
    obs,rewards,terminated,truncated,info  = env.step([-1,1,0,1])
    print(len(obs))
    print(rewards)
    if terminated:
        break
