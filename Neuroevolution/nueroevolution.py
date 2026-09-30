import random, math

grid = [
    ['.', '.', '.', '#', '.', '.'],
    ['.', '#', '.', '#', '.', '.'],
    ['.', '#', '.', '.', '.', '.'],
    ['.', '.', '.', '#', '#', '.'],
    ['#', '#', '.', '.', '.', '.']
]
curr = [0,0]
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
        print(inp)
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
        while tuple(curr) != tuple(goal):
            choice = self.predict(curr,goal)
            x,y = self.move(choice)
            curr[0] +=x
            curr[1] += y
            if curr[0]<0 or curr[0]>=len(grid) or curr[1]<0 or curr[1]>=len(grid[0]) or grid[curr[0]][curr[1]]=='#':
                break
        return curr
        

        

        
    
network = NeuralNetwork()
output = network.full_path(curr,goal)
print(output)
