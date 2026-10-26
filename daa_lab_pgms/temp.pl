centigrade_to_farenheit(C,F):-
F is C * 9/5 + 32.

farenheit_to_centigrade(F,C):-
C is (F-32) * 5/9.

below_freezing(C):-
C<0.