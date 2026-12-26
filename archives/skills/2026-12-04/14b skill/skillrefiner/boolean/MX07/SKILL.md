## Email priority classification

### Conditions
1. If (f) → P0
2. If (b AND c) → P1
3. If (a AND d AND e) → P2
Default: P3

### Evaluation Rules
- Conditions are evaluated in strict sequence. The first true condition determines the priority; subsequent conditions are not evaluated.
- When (b=customer business affected) is true, prioritize P0 only if (f) is explicitly true; otherwise, follow condition order.
- Executive sender (e) alone does not override higher conditions like (f) or (b AND c).