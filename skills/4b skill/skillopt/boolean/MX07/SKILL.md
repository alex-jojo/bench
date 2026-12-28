

If f then P0
If (e and not f) then P2
If (d and not f) then P1
If c then P3
Else P3

If (a and b and c) then P2
If e then P1
If f then P0
Else P3

Condition 1: (f) -> P0
Condition 2: (e) -> P2 (if f is false)
Condition 3: (d) -> P1 (if f is false)
Default: P3

a = The email reports a service failure.
d = The email states a deadline for completing the work.
f = The sender explicitly asks for urgent or immediate action.
