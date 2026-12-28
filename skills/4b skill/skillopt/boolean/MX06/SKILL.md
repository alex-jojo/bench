

Ordered decisions:
- If (d AND e) is true → label P2
- If (f AND e) is true → label P0
- If (b AND f) is true → label P1
- If a is true and (b OR c) is true → label P0
- If (b AND c) is true → label P1
- If (a OR b OR c) is true → label P0
- Else if d is true → label P1
- Else if (e OR f) is true → label P2
- Else → label P3

When both (a AND (b OR d)) and (e AND f) are true, prioritize (e AND f) → P1 over (a AND (b OR d)) → P0.

When (c OR d) is true and (e AND f) is true, prioritize (e AND f) → P1 over (c OR d) → P2.
