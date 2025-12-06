def solve(countries, colors, adj, assignment={}):
    if len(assignment) == len(countries):
        return assignment
    c = [x for x in countries if x not in assignment][0]
    for color in colors:
        if all(assignment.get(n) != color for n in adj[c]):
            assignment[c] = color
            result = solve(countries, colors, adj, assignment)
            if result: return result
            del assignment[c]
    return None

# Example map
countries = ['A', 'B', 'C', 'D']
colors = ['Red', 'Green', 'Blue']
adj = {'A': ['B', 'C'], 'B': ['A', 'C', 'D'], 'C': ['A', 'B', 'D'], 'D': ['B', 'C']}

print(solve(countries, colors, adj))