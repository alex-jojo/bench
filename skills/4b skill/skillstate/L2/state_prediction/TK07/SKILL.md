# One-Step State Transitions

## Action "V1"

- When comparison_case == 'LOW', delta = [0, -1, 0, 0] (evidence: TK07-003)
- When comparison_case == 'EQUAL', delta = [1, 1, 0, -1] (evidence: TK07-012)
- When comparison_case == 'HIGH', delta = [0, -1, 1, 0] (evidence: TK07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in HIGH comparison case: TK07-005 (delta [0,-1,1,0]) and TK07-007 (delta [0,0,1,0]) both apply to A > B, but observed transitions contradict each other.

## Action "V2"

- When B == C, delta = [-1, 0, 0, 1] (evidence: TK07-001)
- When B < C, delta = [-1, 1, -1, 0] (evidence: TK07-002)
- When B > C, delta = [0, 0, -1, 0] (evidence: TK07-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting deltas for B < C: TK07-002 reports [-1, 1, -1, 0] while TK07-008 reports [0, 1, -1, 0]. Both are observed in training data but contradict each other. This inconsistency cannot be resolved with available evidence.

## Action "V3"

- When comparison_case == 'LOW' (C < D), delta = [0, -1, 0, 0] (evidence: TK07-004)
- When comparison_case == 'EQUAL' (C = D), delta = [0, 1, 1, 0] (evidence: TK07-009)
- When comparison_case == 'HIGH' (C > D), delta = [1, -1, 1, 0] (evidence: TK07-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in HIGH (C > D) case: two distinct delta vectors [1,-1,1,0] (TK07-010) and [1,0,1,0] (TK07-011) from incompatible skills. Observed transitions for both are valid but contradict each other. No single rule can reconcile these without additional constraints.
