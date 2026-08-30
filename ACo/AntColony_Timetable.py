import random
#========================================INPUTS=======================================
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

periods = [
    "09:00-10:00",
    "10:00-11:00",
    "11:15-12:15",
    "12:15-01:15",
    "02:00-03:00",
    "03:00-04:00"
]

courses = {
    "AI": {
        "teacher": "T01",
        "batch": "B01",
        "room": "R01",
        "sessions_per_week": 3
    },

    "DBMS": {
        "teacher": "T02",
        "batch": "B01",
        "room": "R02",
        "sessions_per_week": 3
    },

    "ML": {
        "teacher": "T03",
        "batch": "B01",
        "room": "R03",
        "sessions_per_week": 3
    },

    "OS": {
        "teacher": "T04",
        "batch": "B01",
        "room": "R04",
        "sessions_per_week": 2
    },

    "CN": {
        "teacher": "T05",
        "batch": "B01",
        "room": "R05",
        "sessions_per_week": 2
    }
}
#===========================================Structure======================================================
pheromone = [[1]*len(courses) for i in range(len(periods)*len(days))]

class Ant:
    def __init__(self):
        self.session = [[""]for i in range(len(days)*len(periods))]
    def create_session(self):
        temp = {}
        for i,j in courses.items():
            temp[i] = j["sessions_per_week"]
        for i in range(len(days)*len(periods)):
            if not temp:
                self.session[i] = "Free"
                continue
            choice = random.choice(list(temp.keys()))
            self.session[i] = choice
            temp[choice] -= 1
            if temp[choice] == 0:
                del temp[choice]
            
        print(temp,self.session)
ant = Ant()
ant.create_session() 
    