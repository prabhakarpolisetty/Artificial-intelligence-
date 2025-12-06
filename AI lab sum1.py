import heapq

GOAL = (1,2,3,4,5,6,7,8,0)  # 0 is the blank

# Precompute goal positions for Manhattan
GOAL_POS = {val: divmod(i, 3) for i, val in enumerate(GOAL)}
NEIGHBORS = {
    0: [1,3], 1: [0,2,4], 2: [1,5],
    3: [0,4,6], 4: [1,3,5,7], 5: [2,4,8],
    6: [3,7], 7: [4,6,8], 8: [5,7]
}

def is_solvable(state):
    lst = [x for x in state if x != 0]
    inv = sum(1 for i in range(len(lst)) for j in range(i+1, len(lst)) if lst[i] > lst[j])
    return inv % 2 == 0

def manhattan(s):
    return sum(abs(divmod(i,3)[0]-GOAL_POS[val][0]) + abs(divmod(i,3)[1]-GOAL_POS[val][1])
               for i,val in enumerate(s) if val != 0)

def a_star(start):
    if not is_solvable(start):
        return None
    openq = [(manhattan(start), 0, start, None)]  # (f, g, state, parent info)
    came = {}
    seen = {}
    while openq:
        f, g, cur, parent = heapq.heappop(openq)
        if cur in seen and seen[cur] <= g:
            continue
        came[cur] = parent  # parent = (prev_state, move)
        seen[cur] = g
        if cur == GOAL:
            # reconstruct path
            path = []
            node = cur
            while came[node]:
                prev, move = came[node]
                path.append(move)
                node = prev
            return list(reversed(path))
        z = cur.index(0)
        for nb in NEIGHBORS[z]:
            nxt = list(cur)
            nxt[z], nxt[nb] = nxt[nb], nxt[z]
            nxt = tuple(nxt)
            move = ("Up" if nb == z+3 else
                    "Down" if nb == z-3 else
                    "Left" if nb == z+1 else
                    "Right" if nb == z-1 else "?")
            # Note: mapping blank swap to direction is relative; adjust if needed
            heapq.heappush(openq, (g+1 + manhattan(nxt), g+1, nxt, (cur, move)))
    return None

def pretty(state):
    for i in range(0,9,3):
        print(' '.join(str(x) if x else ' ' for x in state[i:i+3]))
    print()

if __name__ == "__main__":
    inp = input("Enter start state (9 numbers, 0 for blank, space-separated):\n")
    start = tuple(int(x) for x in inp.strip().split())
    if len(start) != 9:
        print("Need exactly 9 numbers.")
        exit()
    print("Start:")
    pretty(start)
    if not is_solvable(start):
        print("Unsolvable.")
        exit()
    path = a_star(start)
    if path is None:
        print("No solution found.")
    else:
        print(f"Moves ({len(path)}):", path)
        # show sequence
        state = start
        for m in path:
            z = state.index(0)
            if m == "Up":
                swap = z+3
            elif m == "Down":
                swap = z-3
            elif m == "Left":
                swap = z+1
            elif m == "Right":
                swap = z-1
            else:
                continue
            lst = list(state)
            lst[z], lst[swap] = lst[swap], lst[z]
            state = tuple(lst)
            pretty(state)
