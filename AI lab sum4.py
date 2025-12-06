from itertools import permutations

def solve_cryptarithmetic():
    # Unique letters in the problem
    letters = 'SENDMORY'  # All letters in SEND + MORE = MONEY
    assert len(set(letters)) == len(letters)  # All letters must be unique

    # Try all permutations of digits (0-9) for the 8 unique letters
    for perm in permutations(range(10), len(letters)):
        assign = dict(zip(letters, perm))

        # Leading letters can't be 0
        if assign['S'] == 0 or assign['M'] == 0:
            continue

        # Construct numbers from the letter-digit mapping
        send = assign['S'] * 1000 + assign['E'] * 100 + assign['N'] * 10 + assign['D']
        more = assign['M'] * 1000 + assign['O'] * 100 + assign['R'] * 10 + assign['E']
        money = assign['M'] * 10000 + assign['O'] * 1000 + assign['N'] * 100 + assign['E'] * 10 + assign['Y']

        # Check if the equation is valid
        if send + more == money:
            print("Solution Found!")
            print(f"SEND = {send}")
            print(f"MORE = {more}")
            print(f"MONEY = {money}")
            print("Letter assignments:", assign)
            return

    print("No solution found.")

# Run the program
solve_cryptarithmetic()
