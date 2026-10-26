nqueens(N) :-
    length(Qs, N),
    numlist(1, N, Rows),
    permutation(Rows, Qs),
    safe(Qs),
    board(Qs, 1, B),
    write(board(B)), nl.

safe([]).
safe([Q|Qs]) :- safe(Qs), no_attack(Q, Qs, 1).
no_attack(_, [], _).
no_attack(Q, [Q1|Qs], D) :-
    Q =\= Q1 + D, Q =\= Q1 - D,
    D1 is D + 1, no_attack(Q, Qs, D1).

board([], _, []).
board([R|Rs], C, [q(C,R)|Bs]) :- C1 is C + 1, board(Rs, C1, Bs).