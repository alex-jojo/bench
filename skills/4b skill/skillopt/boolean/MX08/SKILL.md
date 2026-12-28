

Ordered decisions:
- If a AND b → label P0
- Else if b AND d → label P1
- Else if e AND f → label P2
- Else if f AND e → label P3
- Else if c AND e → label P1
- Else if d AND e → label P2
- Else → label P3

Dependencies:
- For condition 1: requires a and b
- For condition 2: requires b and d
- For condition 3: requires e and f
- For condition 4: requires f and e
- For condition 5: requires c and e
- For condition 6: requires d and e
- Default: no conditions met → P3

State transitions:
- When a and b are true → set label to P0
- When b and d are true → set label to P1
- When e and f are true → set label to P2
- When f and e are true → set label to P3
- When c and e are true → set label to P1
- When d and e are true → set label to P2
- Default → set label to P3

Selection:
- Option P0: if a and b are true
- Option P1: if b and d are true or c and e are true
- Option P2: if e and f are true or d and e are true
- Option P3: if f and e are true or none of the above
