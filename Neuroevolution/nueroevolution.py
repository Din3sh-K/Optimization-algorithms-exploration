import random, math, json

grid = [
    list("..#...................................."),
    list("..#..###########################....."),
    list("..#...........................#......"),
    list("..#########################...#......"),
    list("..........................#...#......"),
    list("..........................#...#......"),
    list("..#########################...#......"),
    list("..#...........................#......"),
    list("..#..###########################....."),
    list("..#.................................."),
    list("..###############################...."),
    list("................................#...."),
    list("....###########################.#...."),
    list("....#.........................#.#...."),
    list("....#.#########################.#...."),
    list("....#...........................#...."),
    list("....###########################.#...."),
    list("...............................#.#...."),
    list("....###########################.#...."),
    list("....#...........................#...."),
    list("....#.#########################.#...."),
    list("....#...........................#...."),
    list("....###########################.#...."),
    list("...............................#.#...."),
    list("....###########################.#...."),
    list("....#...........................#...."),
    list("....#.#########################.#...."),
    list("....#...........................#...."),
    list("....###########################.#...."),
    list("................................#...."),
]
start = [0,0]
goal = [len(grid)-1,len(grid[0])-1]


def relu(x):
    return max(0,x)
def softmax(x):
    exp_x = [math.exp(i) for i in x]
    sum_exp_x = sum(exp_x)
    return [i/sum_exp_x for i in exp_x]
class NeuralNetwork:
    '''
    Input layer : 8 neurons (wall_up,wall_left,wall_right,wall_down,x_dir,y_dir,dis_x,dis_y)
    Hidden layer : 16 neurons (dont know why)
    output layer : 4 neurons (up,left,right,down)
    '''

    def __init__(self):
        self.input_neurons = 8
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
    def input_cal(self,curr,goal):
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
    def predict(self,curr,goal):
        inputs = self.input_cal(curr,goal)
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
    def full_path(self,start,goal):
        curr = start[:]
        reached = False
        st = 0
        for i in range(50):
            choice = self.predict(curr,goal)
            x,y = self.move(choice)
            curr[0] +=x
            curr[1] += y
            st+=1
            if curr[0]<0 or curr[0]>=len(grid) or curr[1]<0 or curr[1]>=len(grid[0]) or grid[curr[0]][curr[1]]=='#' or (curr[0] == goal[0] and curr[1] == goal[1]):
                break
        return curr,st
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
                    net.weights_input_hidden[i][j] = random.uniform(-1,1)
        for i in range(net.hidden_neurons):
            if random.random() < 0.1:
                net.hidden_bias[i] = random.uniform(-1,1)

        
        for i in range(net.output_neurons):
            for j in range(net.hidden_neurons):
                if random.random() < 0.1:
                    net.weights_hidden_output[i][j] = random.uniform(-1,1)

        for i in range(net.output_neurons):
            if random.random() < 0.1:
                net.output_bias[i] = random.uniform(-1,1)
        return net
    def fitness(self,network:NeuralNetwork):
        curr,steps = network.full_path(start,goal)
        x,y = curr
        score = 0
        if x == goal[0] and y == goal[1]:
            score+= 1000
        elif x<0 or y<0 or x>=len(grid) or y>=len(grid[0]) or grid[x][y] == '#':
            score-=1000
        
        score+=(1/(1+(((x-goal[0])**2 + (y-goal[1])**2)**0.5)))*100
        score += (1/(1+steps))*100
        return score
    def select_parent(self):
        temp = []
        parent = None
        m = -9999
        for i in range(5):
            curr = random.choice(self.population)
            fit = self.fitness(curr)
            if fit> m:
                parent = curr
                m = fit
        return parent
       
        
    def selection(self):
        
        ranked = sorted(self.population,key = lambda x: -self.fitness(x))
        new_pop = ranked[:5]
        for j in range(self.population_size-5):
            parent1 = self.select_parent()
            parent2 = self.select_parent()
            child = self.crossover(parent1,parent2)
            child = self.mutation(child)
            new_pop.append(child)
        self.population = new_pop[:]
        return ranked[0]
    
    
        

        
temp = NeuralNetwork()   
neuro = Neuroevolution(50)
for i in range(100):
    best = neuro.selection()
    dic = {}
    dic["weights_hidden_input"] = best.weights_input_hidden
    dic["weights_output_hidden"] = best.weights_hidden_output
    dic["hidden_bias"] = best.hidden_bias
    dic["output_bias"] = best.output_bias
    with open ("weights.json",'w') as file:
        json.dump(dic,file)
    print(f"Generation {i+1}")
    print(f"Best fitness : {neuro.fitness(best)}")
    print()
