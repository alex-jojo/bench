

Ordered priority rules:
1. If (a AND d) → P0
2. Else if (b AND c) → P1
3. Else if (e OR f) → P2
4. Else → P3

Where:
a = service failure
b = business affected
c = no workaround
d = deadline stated
e = sender is executive
f = explicit urgent request

**Conflicting Rules from Other Trajectories**
1. If (a AND c) → Label P0 (H15, H07)
2. If (a AND c) → Label P1 (H11)
3. If (b AND d AND e) → Label P1 (H15)
4. If (f AND NOT d) → Label P2 (H19)
5. If b → Label P2 (H03, H13)
