nqueens(N) :-
	numlist(1, N, L),
	permutation(L,Qs),
	safe(Qs),
	board(Qs, 1 , B),
	write(board(B)), n1.

safe([]).
safe([Q|Qs])  :- safe(Qs), check(Q, Qs, 1).
check(_, [], _).
check(Q, [H|T], D) :-
	Q=/+ H+D, Q =/= H - D,
	D1 is D + 1, check(Q, T, D1).

board([], _, []).
board([R|Rs], C, [q(C,R)|Bs]) :- C1 is C + 1, board(Rs, C1, Bs).

?- nqueens(4).
board([q(1,2),q(2,4),q(3,1),q(4,3)])
true ;
board([q(1,3),q(2,1),q(3,4),q(4,2)])
true ;
false.