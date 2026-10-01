from nueroevolution import NeuralNetwork, Neuroevolution
import json

training_grids = [

    # Grid 1
    [
        list("...#...#..#..#."),
        list(".......#....###"),
        list(".......#..##.#."),
        list("....#...#.##..."),
        list(".##.##.#......#"),
        list("...#.....#....#"),
        list(".......#...##.#"),
        list("##............."),
        list("##............#"),
        list("......#..#.####"),
        list(".........#...#."),
        list("...#.###......."),
    ],

    # Grid 2
    [
        list("....#.........#"),
        list(".#..#....##..##"),
        list("......#.......#"),
        list(".....##.##....."),
        list("..##.#....##.#."),
        list("###.......#.##."),
        list(".##........#..#"),
        list("..........#...."),
        list("#.........#...."),
        list("#.#.#..##......"),
        list(".##...........#"),
        list("....#...#......"),
    ],

    # Grid 3
    [
        list(".#..#..#.##.#.."),
        list(".#...#...#....."),
        list(".........##.##."),
        list(".......#......#"),
        list(".....###..#...."),
        list("..#..#.#.###..#"),
        list("#...#.........."),
        list("....#.........."),
        list(".########......"),
        list("##..#....##...."),
        list("......##......."),
        list("..#...#..#...#."),
    ],

    # Grid 4
    [
        list("....####.#.#..."),
        list(".###.......#..."),
        list(".....#......#.."),
        list("##.#...#.###.#."),
        list("....##...#....#"),
        list("...#...#......."),
        list("#.###...#..##.#"),
        list(".#.#...#......."),
        list("#...#..#..#.#.#"),
        list(".#..#.#.....#.#"),
        list(".#..##....#.#.."),
        list("..###.#....#..."),
    ],

    # Grid 5
    [
        list("....##......##."),
        list(".#..#..#.#.##.."),
        list(".....#..##..#.#"),
        list("..#.#.#.#.#...."),
        list("...#.#..##..#.."),
        list("....#.#..#.#..."),
        list("...#####.##...."),
        list("..............."),
        list("#...###.##....#"),
        list("..###.#.#......"),
        list("#.#...#...#...."),
        list("..#..#..#......"),
    ]
]
neuro = None
for grid in training_grids:
    # temp = NeuralNetwork(grid)   
    if not neuro:
        neuro = Neuroevolution(50,grid)
    else:
        neuro.grid = grid
    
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