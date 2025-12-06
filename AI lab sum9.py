from itertools import permutations

def tsp(graph, start):
    n = len(graph)
    cities = list(range(n))
    cities.remove(start)
    min_path = float('inf')

    for perm in permutations(cities):
        cost = 0
        k = start
        for j in perm:
            cost += graph[k][j]
            k = j
        cost += graph[k][start]
        min_path = min(min_path, cost)

    return min_path

# Example graph (4 cities)
graph = [[0, 10, 15, 20],
         [10, 0, 35, 25],
         [15, 35, 0, 30],
         [20, 25, 30, 0]]

print("Minimum tour cost:", tsp(graph, 0))