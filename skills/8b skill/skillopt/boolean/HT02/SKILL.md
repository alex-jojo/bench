

Ordered decisions: (a AND e) -> Songting Hotel; (d AND f) -> Yunbo Hotel; (c OR b) -> Qinglan Hotel; default -> Hechuan Hotel

Dependencies:
- Condition 1: Check (a AND e)
- Condition 2: Check (d AND f)
- Condition 3: Check (c OR b)

Selection constraints:
- Only one option selected based on first true condition
- Default (Hechuan Hotel) used only if all three conditions are false

State transitions: a=TRUE, e=TRUE, d=TRUE, f=FALSE, c=FALSE, b=FALSE -> Songting Hotel; a=TRUE, e=FALSE, d=FALSE, f=TRUE, c=TRUE, b=FALSE -> Qinglan Hotel
