import random, math
from grid_gen import shortest_path_len   # BFS optimal length, from the file I gave you




# start = [0,0]
# goal = [len(grid)-1,len(grid[0])-1]


def relu(x):
    return max(0,x)
def softmax(x):
    exp_x = [math.exp(i) for i in x]
    sum_exp_x = sum(exp_x)
    return [i/sum_exp_x for i in exp_x]
class NeuralNetwork:
    '''
    Input layer : 12 neurons (wall_up,wall_left,wall_right,wall_down,x_dir,y_dir,dis_x,dis_y,another 4 to check if all 4 directions are visted or not)
    Hidden layer : 16 neurons (dont know why)
    output layer : 4 neurons (up,left,right,down)
    '''

    def __init__(self):
        self.input_neurons = 12
        self.hidden_neurons = 16
        self.output_neurons = 4
        #input to hidden layer
        self.weights_input_hidden = [[random.uniform(-1,1) for i in range(self.input_neurons)]for j in range(self.hidden_neurons)]
        #hidden biases
        self.hidden_bias  = [random.uniform(-1,1) for i in range(self.hidden_neurons)]
        #hidden to output layer
        self.weights_hidden_output = [[random.uniform(-1,1) for i in range(self.hidden_neurons)]for j in range(self.output_neurons)]
        #Outpu layer bias
        self.output_bias = [random.uniform(-1,1) for i in range(self.output_neurons)]
      
    def input_cal(self,curr,grid,visited):
        goal = [len(grid)-1,len(grid[0])-1]
        inp = [0,0,0,0]
        if curr[0]>0:
            inp[0] = (int(grid[curr[0]-1][curr[1]]=='#'))
        if curr[1]>0:
            inp[1] = (int(grid[curr[0]][curr[1]-1]=='#'))
        if curr[0]<len(grid)-1:
            inp[2] = (int(grid[curr[0]+1][curr[1]] == '#'))
        if curr[1]<len(grid[0])-1:
            inp[3] = (int(grid[curr[0]][curr[1]+1] == '#'))
        inp.append(1 if curr[0]<= goal[0] else -1)
        inp.append(1 if curr[1]<= goal[1] else -1)
        inp.append(abs(curr[0]-goal[0]))
        inp.append(abs(curr[1]-goal[1]))
        inp.append(1 if (curr[0]+1,curr[1]) in visited else 0)
        inp.append(1 if (curr[0],curr[1]+1) in visited else 0)
        inp.append(1 if (curr[0],curr[1]-1) in visited else 0)
        inp.append(1 if (curr[0]-1,curr[1]) in visited else 0)
        # print(inp)
        return inp[:]
    def move(self,output):
        choice = [0] * self.output_neurons
        choice[output.index(max(output))] = 1
        if choice[0]:
            return [1,0]
        elif choice[1]:
            return [0,-1]
        elif choice[2]:
            return [0,1]
        else:
            return [-1,0]
    def predict(self,curr,grid,visited):
        inputs = self.input_cal(curr,grid,visited)
        hidden = []
        # print(*self.weights_input_hidden,sep = '\n')
        # print(self.weights_hidden_output)
        for i in range(self.hidden_neurons):
            curr_weight_sum = 0
            for j in range(self.input_neurons):
                curr_weight_sum += inputs[j]*self.weights_input_hidden[i][j]
            curr_weight_sum+=self.hidden_bias[i]
            hidden.append(relu(curr_weight_sum))
        output = []
        for i in range(self.output_neurons):
            curr_output_sum = 0
            for j in range(self.hidden_neurons):
                curr_output_sum += hidden[j] * self.weights_hidden_output[i][j]
            curr_output_sum += self.output_bias[i]
            output.append(curr_output_sum)
        
        
        return softmax(output)
    def full_path(self,grid):
        goal = [len(grid)-1,len(grid[0])-1]
        curr = [0,0]
        path = []
        visited = set()
        st = 0
        for i in range(50):
            visited.add((curr[0],curr[1]))
            choice = self.predict(curr,grid,visited)
            path.append((curr[0],curr[1]))
            x,y = self.move(choice)
            curr[0] +=x
            curr[1] += y

            st+=1
            if curr[0]<0 or curr[0]>=len(grid) or curr[1]<0 or curr[1]>=len(grid[0])  or grid[curr[0]][curr[1]] == '#' or (curr[0] == goal[0] and curr[1] == goal[1]):
                break
        return curr,st,path[:]
class Neuroevolution:
    def __init__(self,population_size):
        self.population_size = population_size
        self.population = [NeuralNetwork() for i in range(population_size)]

    def crossover(self,parent1:NeuralNetwork,parent2:NeuralNetwork):
        new_gene = NeuralNetwork()

        #input - hidden weights
        for i in range(new_gene.hidden_neurons):
            for j in range(new_gene.input_neurons):
                if random.random() <0.5:
                    new_gene.weights_input_hidden[i][j]  = parent1.weights_input_hidden[i][j]
                else:
                    new_gene.weights_input_hidden[i][j] = parent2.weights_input_hidden[i][j]

        #Hidden bias
        for i in range(new_gene.hidden_neurons):
            if random.random() <0.5:
                new_gene.hidden_bias[i] = parent1.hidden_bias[i]
            else:
                new_gene.hidden_bias[i] = parent2.hidden_bias[i]

        # hidden - output neurons
        for i in range(new_gene.output_neurons):
            for j in range(new_gene.hidden_neurons):
                if random.random() < 0.5:
                    new_gene.weights_hidden_output[i][j] = parent1.weights_hidden_output[i][j]
                else:
                    new_gene.weights_hidden_output[i][j] = parent2.weights_hidden_output[i][j]

        #Output bias
        for i in range(new_gene.output_neurons):
            if random.random() <0.5:
                new_gene.output_bias[i] = parent1.output_bias[i]
            else:
                new_gene.output_bias[i] = parent2.output_bias[i]
        return new_gene
    def mutation(self,net:NeuralNetwork):
        for i in range(net.hidden_neurons):
            for j in range(net.input_neurons):
                if random.random() < 0.1:
                    net.weights_input_hidden[i][j] += random.gauss(0,0.2)
        for i in range(net.hidden_neurons):
            if random.random() < 0.1:
                net.hidden_bias[i]  += random.gauss(0,0.2)

        
        for i in range(net.output_neurons):
            for j in range(net.hidden_neurons):
                if random.random() < 0.1:
                    net.weights_hidden_output[i][j]  += random.gauss(0,0.2)

        for i in range(net.output_neurons):
            if random.random() < 0.1:
                net.output_bias[i] += random.gauss(0,0.2)
        return net


    def fitness(self, network: NeuralNetwork, grids):
        total_fitness = 0

        for grid in grids:
            R, C = len(grid), len(grid[0])
            goal = [R - 1, C - 1]

            curr, steps, path = network.full_path(grid)
            x, y = curr

            # did the run end by hitting a wall or leaving the grid?
            crashed = (x < 0 or y < 0 or x >= R or y >= C or grid[x][y] == '#')

            # 1. EXPLORATION: fraction of open cells reached (0..1)
            open_cells = sum(row.count('.') for row in grid)
            unique = len(set(path))
            fitness = 300 * unique / open_cells

            # 2. LOOPING: revisits are wasted moves
            revisits = len(path) - unique
            fitness -= 2 * revisits

            # 3. CRASH
            if crashed:
                fitness -= 1500

            # 4. TINY GOAL HINT (only if it ended on a valid cell)
            elif curr != goal:
                fitness += 50 * (1 - math.dist(curr, goal) / math.dist((0, 0), goal))

            # 5. SOLVING: dominates everything, scaled by efficiency vs BFS optimal
            if curr == goal:
                optimal = shortest_path_len(grid)
                fitness += 1000 + 500 * (optimal / steps)

            total_fitness += fitness

        return total_fitness / len(grids)    # average, so the score doesn't depend on set size

    def select_parent(self,grids):
        temp = []
        parent = None
        m = -9999
        for i in range(5):
            curr = random.choice(self.population)
            fit = self.fitness(curr,grids)
            if fit> m:
                parent = curr
                m = fit
        return parent
       
        
    def selection(self,grids):
        
        ranked = sorted(self.population,key = lambda x: -self.fitness(x,grids))
        
        new_pop = ranked[:5]
        for j in range(self.population_size-5):
            parent1 = self.select_parent(grids)
            parent2 = self.select_parent(grids)
            child = self.crossover(parent1,parent2)
            child = self.mutation(child)
            new_pop.append(child)
        self.population = new_pop[:]
        return ranked[0]
    
    
        

        
# temp = NeuralNetwork()   
# neuro = Neuroevolution(50)
# for i in range(100):
#     best = neuro.selection()
#     dic = {}
#     dic["weights_hidden_input"] = best.weights_input_hidden
#     dic["weights_output_hidden"] = best.weights_hidden_output
#     dic["hidden_bias"] = best.hidden_bias
#     dic["output_bias"] = best.output_bias
#     with open ("weights.json",'w') as file:
#         json.dump(dic,file)
#     print(f"Generation {i+1}")
#     print(f"Best fitness : {neuro.fitness(best)}")
#     print()
