import networkx as nx

from collections import Counter


def build_graph(puzzle_input):
    adj_dict = dict()
    for line in puzzle_input:
        node_str, edges_str = line.split('-')
        node = int(node_str)
        edges = [int(x) for x in edges_str.split(',')]
        if adj_dict.get(node):
            adj_dict[node].extend(edges)
        else:
            adj_dict[node] = edges
        for edge in edges:
            if adj_dict.get(edge):
                adj_dict[edge].append(node)
            else:
                adj_dict[edge] = [node]

    return nx.Graph(adj_dict)


def part_one(puzzle_input):
    graph = build_graph(puzzle_input)
    leaf_nodes = [node for node in graph.nodes() if graph.degree(node) == 3]
    paths = {node: [] for node in graph.nodes() if node not in leaf_nodes}
    for node in paths.keys():
        for leaf in leaf_nodes:
            paths[node].append(nx.shortest_path_length(graph, node, leaf))

    max_path = max([max(paths[x]) for x in paths])
    for k, v in paths.items():
        allowed = [4, 8] if max_path > 3 else [4]
        if sorted(set(Counter(v).values())) == allowed:
            return k


def part_two(puzzle_input):
    pass


if __name__ == '__main__':

    with open('input.txt', 'r') as f:
        input_split = f.read().split('\n<test>\n')
        vals = input_split[0].split('\n')
        test_input = input_split[1].split('\n')

    assert part_one(test_input) == 6
    # assert part_two(test_input) == None

    print(part_one(vals))  # 1607 is too high, 363 too low
    # print(part_two(vals))
