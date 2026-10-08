import json
from Neuroevolution.GRID.nueroevolution import NeuralNetwork
with open("weights.json",'r') as f:
    weights = json.load(f)

test_grids = [
    # Grid 1 (optimal 26 moves)
    [
        list(".#........."),
        list(".#.########"),
        list(".#........."),
        list(".#########."),
        list(".....#....."),
        list("####.#.###."),
        list("...#.#.#.#."),
        list(".###.#.#.#."),
        list(".......#..."),
    ],

    # Grid 2 (optimal 38 moves)
    [
        list(".#.....#..."),
        list(".###.#.#.#."),
        list(".....#.#.#."),
        list("######.#.#."),
        list(".#.....#.#."),
        list(".#.#######."),
        list("...#......."),
        list(".#######.#."),
        list(".........#."),
    ],

    # Grid 3 (optimal 34 moves)
    [
        list(".#........."),
        list(".#######.#."),
        list(".#...#...#."),
        list(".#.#.#.###."),
        list("...#...#.#."),
        list("########.#."),
        list("...#...#..."),
        list(".###.#.#.##"),
        list(".....#....."),
    ],

    # Grid 4 (optimal 34 moves)
    [
        list("...#...#..."),
        list("##.#.#.#.#."),
        list("...#.#...#."),
        list(".#########."),
        list(".......#..."),
        list("######.#.#."),
        list("...#...#.#."),
        list(".#.#.###.#."),
        list(".#.......#."),
    ],

    # Grid 5 (optimal 26 moves)
    [
        list(".#........."),
        list(".#####.####"),
        list(".....#.#..."),
        list("####.#.#.#."),
        list(".....#.#.#."),
        list(".#####.#.#."),
        list("...#.....#."),
        list("##.#######."),
        list("..........."),
    ],
]
temp = NeuralNetwork()

temp.hidden_bias = weights["hidden_bias"]
temp.weights_input_hidden = weights["weights_input_hidden"]
temp.weights_hidden_output = weights["weights_hidden_output"]
temp.output_bias = weights["output_bias"]
# print(len(grid),len(grid[0]))
# print(weights)
for grid in test_grids:
    q,w,e = temp.full_path(grid)
    print(q,w)
    print(e)
# weights = json.load()