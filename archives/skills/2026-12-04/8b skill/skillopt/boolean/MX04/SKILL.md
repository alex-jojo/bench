

## Condition Evaluation Priority
1. Check for explicit urgent request (f) - assign P0 if true
2. If false, check for stated deadline (d) - assign P1 if true
3. If false, check for service failure (a) - assign P0 if true
4. If false, check business impact (b) - assign P1 if true
5. If false, check workaround availability (c) - assign P2 if true
6. If false, check executive sender (e) - assign P0 if true
7. Default to P3 if all conditions false

## Priority Mapping Rules
- Any true condition from (a, d, f) = P0
- True condition from (b) = P1
- True condition from (c) = P2
- All false = P3
- Deadline (d) overrides all conditions if present
- Urgent request (f) always overrides all other conditions
