## Email priority classification

### Public task semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=explicit deadline, e=executive sender, f=urgent request. Each is true or false.

### Ordered conditions
1. (f) → P0
2. (d) → P1
3. ((a AND c) AND (NOT b AND NOT f)) → P3
Default: P2

### Guardrails
- If (a AND b AND c) is true, P0 is required regardless of other conditions.
- If (e AND (c OR d)) is true, P1 is required even without a or b.
- If (d AND e) is true, P1 overrides any lower-priority condition involving f.

### Feedback semantics
Each submission is evaluated against the current email's facts and the above conditions. Correctness is confirmed by terminal feedback.