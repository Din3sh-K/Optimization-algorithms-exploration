
import random
length = 2
pheremone = {"B":4,"C":2}
distance = {"B":2,"C":4}
choices = ['B','C']
evaporation_rate = 0.2
def attract(p,d):
    return p/d
atractiveness = {}
def calculate_attractiveness():
    for i in choices:
        atractiveness[i] = (attract(pheremone[i],distance[i]))
prob = {}
def calculate_probability():
    for i in choices:
        prob[i] = (atractiveness[i]/sum(atractiveness.values()))
for j in range(50):
    count = {'B':0,'C':0}

    calculate_attractiveness()
    calculate_probability()
    for i in range(100):
        count[random.choices(choices,weights=prob.values(),k=1)[0]] +=1
    for i in choices:
        pheremone[i] = ((pheremone[i]*(1-evaporation_rate))+(count[i]*(1/distance[i])))
    
    print("Iteration :",j)
    print("COUNT : ",count)
    print("Pheromone :",pheremone)
    print('-'*50)


