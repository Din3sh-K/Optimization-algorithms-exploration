warehouse = {
    "location": "Warehouse",
    "coordinates": (50, 50)
}

deliveries = {
    1: {
        "location": "Avadi",
        "coordinates": (12, 78),
        "deadline": 8
    },

    2: {
        "location": "Adyar",
        "coordinates": (83, 21),
        "deadline": 5
    },

    3: {
        "location": "Ambattur",
        "coordinates": (27, 91),
        "deadline": 12
    },

    4: {
        "location": "Velachery",
        "coordinates": (71, 34),
        "deadline": 7
    },

    5: {
        "location": "Porur",
        "coordinates": (18, 42),
        "deadline": 10
    },

    6: {
        "location": "Mylapore",
        "coordinates": (62, 16),
        "deadline": 4
    },

    7: {
        "location": "Tambaram",
        "coordinates": (91, 73),
        "deadline": 15
    },

    8: {
        "location": "Anna Nagar",
        "coordinates": (34, 63),
        "deadline": 6
    },

    9: {
        "location": "Guindy",
        "coordinates": (58, 39),
        "deadline": 9
    },

    10: {
        "location": "Poonamallee",
        "coordinates": (7, 24),
        "deadline": 11
    },

    11: {
        "location": "Nungambakkam",
        "coordinates": (45, 18),
        "deadline": 3
    },

    12: {
        "location": "Sholinganallur",
        "coordinates": (76, 82),
        "deadline": 14
    }
}
#===============================Supporting functions=======================================
def calc_dist(c1,c2):
    x1,y1 = c1
    x2,y2 = c2
    return ((x1-x2)**2 + (y1-y2)**2)**0.5
distance = [[calc_dist(deliveries[i+1]["coordinates"],deliveries[j+1]["coordinates"] ) for j in range(len(deliveries))] for i in range(len(deliveries))]
print(distance)
