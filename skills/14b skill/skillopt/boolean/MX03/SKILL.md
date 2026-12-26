

**Ordered Conditions for Priority Labeling**
1. If (e AND f) is true → Label P0
2. Else if d is true → Label P1
3. Else if (a AND b AND c) is true → Label P2
4. Else if (a AND c) is true → Label P2
5. Else if e is true → Label P1
6. Default → Label P3

**Key Constraints**
- (e) = sender is an executive
- (f) = explicit urgent request
- (a, b, c) = service failure + business impact + no workaround
- (d) = deadline stated
