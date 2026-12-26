## Email priority classification

### Conditions
1. (a AND b AND c) → P0
2. (e AND f) → P1
3. e → P2
Default → P3

### Evaluation precedence
Conditions must be evaluated in strict sequence. Only use the first matching condition; if none match, apply the default. Executive urgency (e) or explicit requests (f) take precedence over service impact factors when both apply. A deadline (d) alone does not justify higher priority without required combinations. When f is true and no other urgent factors are present, prioritize P1 over default P3.