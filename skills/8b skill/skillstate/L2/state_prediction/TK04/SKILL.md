# One-Step State Transitions

## Action "V1"

- When comparison_case == 'EQUAL', delta = [-1, 0, 1, 0] (evidence: TK04-001)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for comparison_case == 'LOW' (A < B) has conflicting evidence with counterexamples where A ≥ B. The rule for comparison_case == 'HIGH' (A > B) is consistent with all observed examples. The rule for comparison_case == 'LOW' is uncertain due to contradictions with other cases.

## Action "V2"

- When B < C, level_delta (evidence: TK04-003)
- When B == C, level_delta (evidence: TK04-006)
- When B > C, level_delta (evidence: TK04-007)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for V2 depends on the comparison between B and C. When B < C, the delta is [0,0,0,1]. When B == C, the delta is [0,1,1,0]. When B > C, the delta is [1,-1,1,0]. The observed data confirms these deltas for their respective cases, but no single rule applies unconditionally to all scenarios.

## Action "V3"

- When C > D, delta [0, -1, 0, +1] (evidence: TK04-002)
- When C == D, delta [0, 0, 0, +1] (evidence: TK04-004)
- When C < D, delta [1, 0, 1, -1] (evidence: TK04-009)

The effect is unknown when no single branch applies.
