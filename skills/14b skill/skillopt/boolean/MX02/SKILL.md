

Priority Decision Rules:
1. If (a AND b) is true → label P0
2. Else if (c AND d) is true → label P0
3. Else if (a AND e) is true → label P1
4. Else if (e AND f) is true → label P2
5. Else if (f) is true → label P2
6. Else if (e) is true → label P2
Default: label P3

Condition Dependencies:
- P0 requires either (a AND b) or (c AND d), overriding all other conditions.
- P1 applies only if (a AND e) is true and neither (a AND b) nor (c AND d) are true.
- P2 applies if (e AND f), (f), or (e) is true, and higher conditions are false.
- P3 is the fallback when no conditions apply.
