% Best First Search in Prolog

% ----------- Knowledge Base -----------
% Graph edges: edge(Node, Neighbor, Cost)
edge(a, b, 1).
edge(a, c, 3).
edge(b, d, 3).
edge(b, e, 1).
edge(c, f, 2).
edge(d, g, 1).
edge(e, g, 6).
edge(f, g, 1).

% Heuristic values: h(Node, Value)
h(a, 7).
h(b, 6).
h(c, 4).
h(d, 4).
h(e, 5).
h(f, 2).
h(g, 0).

% ----------- Best First Search Algorithm -----------

best_first_search(Start, Goal, Path) :-
    bfs([[Start]], Goal, Path).

% Main BFS loop
bfs([[Goal|Rest]|_], Goal, Path) :-
    reverse([Goal|Rest], Path).    % Goal found, reverse to get path

bfs([CurrentPath|OtherPaths], Goal, Path) :-
    CurrentPath = [CurrentNode|_],
    findall([NextNode|CurrentPath],
            (edge(CurrentNode, NextNode, _), \+ member(NextNode, CurrentPath)),
            NewPaths),
    evaluate_paths(NewPaths, ScoredPaths),
    append(OtherPaths, ScoredPaths, AllPaths),
    sort_paths(AllPaths, SortedPaths),
    bfs(SortedPaths, Goal, Path).

% Evaluate paths using heuristic
evaluate_paths([], []).
evaluate_paths([[Node|Rest]|T], [[Node|Rest]-Score|ET]) :-
    h(Node, Score),
    evaluate_paths(T, ET).

% Sort paths based on heuristic
sort_paths(Paths, Sorted) :-
    keysort(Paths, SortedPairs),
    pairs_values(SortedPairs, Sorted).

% Helper: Extract values from Key-Value pairs
pairs_values([], []).
pairs_values([_-V|T], [V|TV]) :-
    pairs_values(T, TV).
