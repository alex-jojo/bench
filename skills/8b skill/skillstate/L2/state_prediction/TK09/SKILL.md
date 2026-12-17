# One-Step State Transitions

## Action "V1"

- When comparison_case == 'LOW' (A < B), level_delta [0, -1, -1, 0] (evidence: TK09-004)
- When comparison_case == 'EQUAL' (A == B), level_delta [0, 0, -1, 0] (evidence: TK09-006)
- When comparison_case == 'HIGH' (A > B), level_delta [0, -1, 1, 1] (evidence: TK09-005)

The effect is unknown when no single branch applies.

### Unresolved

- The HIGH case (A > B) has conflicting evidence. One transition (TK09-009) shows delta [0,0,1,1] while the majority of transitions (TK09-005) show delta [0,-1,1,1]. This discrepancy requires further clarification.

## Action "V2"

- When B < C, level_delta [0, 0, 0, 1] (evidence: TK09-007)
- When B == C, level_delta [-1, 0, 1, 0] (evidence: TK09-003)
- When B > C, level_delta [0, 1, -1, 1] (evidence: TK09-010)

The effect is unknown when no single branch applies.

## Action "V3"

- When C == D, level_delta [-1,-1,1,0] (evidence: TK09-001)
- When C < D, level_delta [-1,0,0,1] (evidence: TK09-002)
- When C > D, level_delta [0,0,1,0] (evidence: TK09-008)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for V3 is conditional on the comparison between C and D. The delta vector is determined by whether C is equal to, less than, or greater than D. Each case is governed by its respective bucket, but no single delta vector applies universally for all comparison cases.
