

Ordered decisions:
1. (a AND b) → P0
2. (c AND d) → P1
3. (e AND f) → P2
Default: P3

Dependencies:
- Condition 1 requires a=TRUE and b=TRUE
- Condition 2 requires c=TRUE and d=TRUE
- Condition 3 requires e=TRUE and f=TRUE
- Default P3 if all conditions fail

State transitions:
- If (a AND b) is TRUE, set priority to P0
- If (c AND d) is TRUE, set priority to P1
- If (e AND f) is TRUE, set priority to P2
- If all conditions fail, default to P3
