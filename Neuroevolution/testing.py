import json
from nueroevolution import NeuralNetwork
with open("weights.json",'r') as f:
    weights = json.load(f)

test_grids = [

    # Grid 1
    [
        list("...#..........."),
        list("...#.########.."),
        list("...#........#.."),
        list(".##########.#.."),
        list("............#.."),
        list("..############."),
        list("..............."),
        list(".############.."),
        list(".#............."),
        list(".#.############"),
        list(".#............."),
        list("..............."),
    ],

    # Grid 2
    [
        list("........#......"),
        list("#########......"),
        list("........######."),
        list(".#############."),
        list("..............."),
        list(".##############"),
        list("..............."),
        list("#############.."),
        list("..............."),
        list("..#############"),
        list("..............."),
        list("..............."),
    ],

    # Grid 3
    [
        list("..#............"),
        list("..#..########.."),
        list("..#..#........."),
        list("..#..#.########"),
        list("..#..#........."),
        list("..####.########"),
        list("..............."),
        list("#############.."),
        list("..............."),
        list("..############."),
        list("..............."),
        list("..............."),
    ],

    # Grid 4
    [
        list("..............."),
        list(".############."),
        list(".#...........#"),
        list(".#.#########.#"),
        list(".#.#.......#.#"),
        list(".#.#.#####.#.#"),
        list(".#.#.#...#.#.#"),
        list(".#.#.#.#.#.#.#"),
        list(".#...#.#...#.#"),
        list(".#####.#####.#"),
        list(".............#"),
        list("..............."),
    ],

    # Grid 5
    [
        list("..#............"),
        list("..#.#########.."),
        list("..#.#.......#.."),
        list("..#.#.#####.#.."),
        list("....#.#...#.#.."),
        list("#####.#.#.#.###"),
        list(".....#.#.#....."),
        list("..####.#.#####."),
        list("..#....#......."),
        list("..#.##########."),
        list("..#............"),
        list("..............."),
    ]
]
# print(len(grid),len(grid[0]))
# print(weights)
for grid in test_grids:
    temp = NeuralNetwork(grid)

    temp.hidden_bias = weights["hidden_bias"]
    temp.weights_input_hidden = weights["weights_hidden_input"]
    temp.weights_hidden_output = weights["weights_output_hidden"]
    temp.output_bias = weights["output_bias"]
    print(temp.full_path())
# weights = json.load()