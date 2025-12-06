import heapq

def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    heap = [(0 + heuristic(start, goal), 0, start, [start])]
    visited = set()

    while heap:
        f, g, current, path = heapq.heappop(heap)
        if current == goal:
            return path

        if current in visited:
            continue
        visited.add(current)

        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = current[0]+dx, current[1]+dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                next_node = (nx, ny)
                if next_node not in visited:
                    heapq.heappush(heap, (g+1+heuristic(next_node, goal), g+1, next_node, path + [next_node]))
    return None

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

# Example grid (0 = free, 1 = obstacle)
grid = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0]
]

start = (0, 0)
goal = (3, 4)

path = astar(grid, start, goal)
print("Path:", path)