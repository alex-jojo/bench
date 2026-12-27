# One-Step State Transitions

## Action "V1"

- When A > B, delta = [0, 1, 0, 0] (evidence: TK08-012)
- When A == B, delta = [1, -1, -1, 0] (evidence: TK08-013)
- When A < B, delta = [0, -1, 0, 1] (evidence: TK08-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When B == C, delta = [-1, -1, 0, 0] (evidence: TK08-001)
- When B > C, delta = [-1, 1, -1, 0] (evidence: TK08-005)
- When B < C, delta = [0, -1, 0, 0] (evidence: TK08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting delta vectors for B > C: [-1, 1, -1, 0] (TK08-005) and [-1, 1, 0, 0] (TK08-006) are observed in training data. No single rule can reconcile these discrepancies without further evidence.

## Action "V3"

- When comparison_case == 'EQUAL', next_state = [before[0] + 1, before[1], before[2], before[3]] (evidence: TK08-014)

The effect is unknown when no single branch applies.

### Unresolved

- When V3 is opened and C > D (HIGH), conflicting rules suggest deltas [-1,0,0,-1] and [0,0,0,-1], making the correct delta indeterminate.
- When V3 is opened and C < D (LOW), conflicting rules suggest deltas [-1,0,-1,1], [0,0,-1,1], and [-1,0,0,1], making the correct delta indeterminate.
