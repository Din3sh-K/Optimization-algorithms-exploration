import json
import random
import numpy as np
import gymnasium as gym
import flappy_bird_gymnasium  # registers FlappyBird-v0


# ---------------- Network ----------------
class NeuralNetwork:
    def __init__(self, n_in, n_hidden=16, n_out=2, genome=None):
        self.n_in, self.n_hidden, self.n_out = n_in, n_hidden, n_out
        self.size = n_hidden * n_in + n_hidden + n_out * n_hidden + n_out
        self.genome = np.random.uniform(-1, 1, self.size) if genome is None else genome

    def _unpack(self):
        g, i = self.genome, 0
        W1 = g[i:i + self.n_hidden * self.n_in].reshape(self.n_hidden, self.n_in); i += W1.size
        b1 = g[i:i + self.n_hidden]; i += self.n_hidden
        W2 = g[i:i + self.n_out * self.n_hidden].reshape(self.n_out, self.n_hidden); i += W2.size
        b2 = g[i:i + self.n_out]
        return W1, b1, W2, b2

    def act(self, obs):
        W1, b1, W2, b2 = self._unpack()
        h = np.tanh(W1 @ obs + b1)
        out = W2 @ h + b2
        return int(np.argmax(out))  # 0 = do nothing, 1 = flap


# ---------------- Neuroevolution ----------------
class Neuroevolution:
    def __init__(self, env, population_size=50, elite=5, mutation_rate=0.1,
                 mutation_std=0.2, max_steps=3000, eval_seeds=3):
        self.env = env
        self.n_in = env.observation_space.shape[0]
        self.pop_size = population_size
        self.elite = elite
        self.mut_rate = mutation_rate
        self.mut_std = mutation_std
        self.max_steps = max_steps
        self.eval_seeds = eval_seeds
        self.population = [NeuralNetwork(self.n_in) for _ in range(population_size)]

    def fitness(self, net, seeds):
        total = 0.0
        for s in seeds:
            obs, _ = self.env.reset(seed=s)
            ep_reward = 0.0
            for _ in range(self.max_steps):
                obs, reward, terminated, truncated, info = self.env.step(
                    net.act(np.asarray(obs, dtype=np.float64)))
                ep_reward += reward
                if terminated or truncated:
                    break
            total += ep_reward
        return total / len(seeds)

    def crossover(self, p1, p2):
        mask = np.random.rand(p1.size) < 0.5
        return NeuralNetwork(self.n_in, genome=np.where(mask, p1.genome, p2.genome))

    def mutate(self, net):
        mask = np.random.rand(net.size) < self.mut_rate
        net.genome = net.genome + mask * np.random.normal(0, self.mut_std, net.size)
        return net

    def tournament(self, scored, k=5):
        return max(random.sample(scored, k), key=lambda x: x[0])[1]

    def step_generation(self):
        # same pipe layouts for everyone this generation -> fair comparison,
        # new layouts every generation -> no memorizing
        seeds = [random.randint(0, 10**6) for _ in range(self.eval_seeds)]
        scored = [(self.fitness(n, seeds), n) for n in self.population]
        scored.sort(key=lambda x: -x[0])

        new_pop = [NeuralNetwork(self.n_in, genome=n.genome.copy()) for _, n in scored[:self.elite]]
        while len(new_pop) < self.pop_size:
            child = self.crossover(self.tournament(scored), self.tournament(scored))
            new_pop.append(self.mutate(child))
        self.population = new_pop
        return scored[0]  # (best_fitness, best_net)


def save(net, path="flappy_best.json"):
    with open(path, "w") as f:
        json.dump({"genome": net.genome.tolist(), "n_in": net.n_in}, f)


def load(path="flappy_best.json"):
    with open(path) as f:
        d = json.load(f)
    return NeuralNetwork(d["n_in"], genome=np.array(d["genome"]))


def play(net, episodes=3, max_steps=100000):
    env = gym.make("FlappyBird-v0", render_mode="human", use_lidar=False)
    for _ in range(episodes):
        obs, _ = env.reset()
        for _ in range(max_steps):
            obs, r, term, trunc, info = env.step(net.act(np.asarray(obs, dtype=np.float64)))
            if term or trunc:
                print("score:", info.get("score"))
                break
    env.close()


if __name__ == "__main__":
    env = gym.make("FlappyBird-v0", render_mode=None, use_lidar=False)  # headless = fast
    evo = Neuroevolution(env, population_size=50)

    best_net = None
    for gen in range(1, 101):
        best_fit, best_net = evo.step_generation()
        save(best_net)
        print(f"Gen {gen:3d} | best fitness {best_fit:8.2f}")
        if best_fit > 0.1 * evo.max_steps * 0.9:  # survived nearly the whole cap
            print("Solved (survives the step cap).")
            break

    env.close()
    play(best_net)  # watch the best bird