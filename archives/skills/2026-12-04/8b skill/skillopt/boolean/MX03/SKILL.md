

## Priority Evaluation Rules
1. Check service failure (a) - P0 if true
2. If false, check customer impact (b) - P1 if true
3. If false, check workaround availability (c) - P2 if true
4. If false, check deadline (d) - P2 if true
5. If false, check executive sender (e) - P1 if true
6. If false, check urgent request (f) - P1 if true
7. Default to P3 if all false

## Condition Evaluation Order
Always evaluate in this sequence: a → b → c → d → e → f. Deadline (d) overrides sender status (e/f) in tie-breaking scenarios.

## Fact Mapping Guidelines
- (a ∧ b) = P0
- (c ∧ ¬d) = P1
- (e ∧ d) = P0
- (f ∧ ¬a) = P1
- Standard requests with no critical factors = P3

If deadline (d) and customer impact (b) are present without urgent request (f), label P3.
