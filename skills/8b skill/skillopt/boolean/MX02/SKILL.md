

Ordered decisions:
1. If (d OR f) → P0
2. If (a OR c) → P1
3. If (b OR e) → P2
Default: P3

Dependencies:
- a = service failure
- b = customer affected
- c = no workaround
- d = deadline
- e = sender is executive
- f = urgent request

State transitions: evaluate conditions in order, first true condition determines label
