from itertools import permutations

def solve_cryptarithmetic(puzzle):
    """
    Solves a cryptarithmetic puzzle in the form 'WORD + WORD = RESULT'
    Returns a dictionary mapping letters to digits or None if no solution is found.
    """
    # Remove spaces and split puzzle
    puzzle = puzzle.replace(" ", "")
    left, result = puzzle.split('=')
    words = left.split('+')
    words.append(result)

    # Get all unique letters
    letters = set(''.join(words))
    if len(letters) > 10:
        return None  # Too many letters

    letters = list(letters)

    for perm in permutations(range(10), len(letters)):
        mapping = dict(zip(letters, perm))

        # Check for leading zeros
        if any(mapping[word[0]] == 0 for word in words):
            continue

        # Convert each word to its numeric value
        def word_to_number(word):
            return int(''.join(str(mapping[c]) for c in word))

        total = sum(word_to_number(word) for word in words[:-1])
        result_value = word_to_number(words[-1])

        if total == result_value:
            return mapping

    return None


# Example usage
puzzle = "SEND + MORE = MONEY"
mapping = solve_cryptarithmetic(puzzle)

if mapping:
    print("Solution found!")
    print("Letter to digit mapping:")
    for k in sorted(mapping):
        print(f"{k} = {mapping[k]}")

    # Translate words
    def translate(word): return ''.join(str(mapping[c]) for c in word)
    words = puzzle.replace(" ", "").split('=')
    left = words[0].split('+')
    right = words[1]

    print("\nNumeric form:")
    print(f"{' + '.join(translate(w) for w in left)} = {translate(right)}")

else:
    print("No solution found.")
