% 8 Puzzle Prolog

% Goal state is predefined
goal_state([1, 2, 3,
            4, 5, 6,
            7, 8, 0]).

% Move: swap 0 with tile to the right
move(State, NewState) :-
    append(Left, [0, Tile | Right], State),
    append(Left, [Tile, 0 | Right], NewState).

% Move: swap 0 with tile to the left
move(State, NewState) :-
    append(Left, [Tile, 0 | Right], State),
    append(Left, [0, Tile | Right], NewState).

% Start solving: user gives input as a list
solve_puzzle(State) :-
    move(State, NewState),
    write('One possible move: '), write(NewState), nl,
    (goal_state(NewState) ->
        write('Reached goal state!');
        write('Not yet the goal state.')).