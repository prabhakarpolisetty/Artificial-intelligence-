from collections import deque

def water_jug_bfs(jug1_capacity, jug2_capacity, target):
    visited = set()
    queue = deque()
    path = {}

    # Initial state: (0, 0)
    queue.append((0, 0))
    path[(0, 0)] = None

    while queue:
        a, b = queue.popleft()

        if (a, b) in visited:
            continue
        visited.add((a, b))

        # 🎯 Goal reached
        if a == target:
            print("Steps to reach Jug1 = 2L:\n")
            steps = []
            while True:
                steps.append((a, b))
                if path[(a, b)] is None:
                    break
                (a, b) = path[(a, b)]
            steps.reverse()
            for i, (x, y) in enumerate(steps):
                print(f"Step {i}: Jug1 = {x}L, Jug2 = {y}L")
            return

        # Generate all next possible states
        next_states = [
            (jug1_capacity, b),  # Fill Jug1
            (a, jug2_capacity),  # Fill Jug2
            (0, b),              # Empty Jug1
            (a, 0),              # Empty Jug2
            # Pour Jug2 → Jug1
            (min(a + b, jug1_capacity), b - (min(a + b, jug1_capacity) - a)),
            # Pour Jug1 → Jug2
            (a - (min(a + b, jug2_capacity) - b), min(a + b, jug2_capacity))
        ]

        for state in next_states:
            if state not in visited:
                queue.append(state)
                path[state] = (a, b)

    print("No solution found.")

# Run the program
water_jug_bfs(4, 3, 2)


