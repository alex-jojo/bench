# One-Step State Transitions

## Action "V1"

- When A < B, delta = [0, -1, 0, 1] (B decreases by 1, D increases by 1) (evidence: TK08-008)
- When A > B, delta = [0, 1, 0, 0] (B increases by 1) (evidence: TK08-012)
- When A == B, delta = [1, -1, -1, 0] (A increases by 1, B and C decrease by 1) (evidence: TK08-013)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, delta = [-1, 1, -1, 0] for [A, B, C, D] with clamping to zero (evidence: TK08-005)
- When B == C, delta = [-1, -1, 0, 0] for [A, B, C, D] with clamping to zero (evidence: TK08-001)
- When B < C, delta = [0, -1, 0, 0] for [A, B, C, D] with clamping to zero (evidence: TK08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting deltas for B > C: TK08-005 ([-1,1,-1,0]) vs TK08-011 ([0,1,-1,0]) and TK08-006 ([-1,1,0,0]) suggest inconsistencies in observed behavior for this case. The majority of transitions support [-1,1,-1,0] but some cases show different results.

## Action "V3"

- When comparison_case is LOW (C < D), next_state = [max(0, before[0] - 1), before[1], max(0, before[2] - 1), before[3] + 1] with clamping (evidence: TK08-002, TK08-004, TK08-009)
- When comparison_case is HIGH (C > D), next_state = [max(0, before[0] - 1), before[1], before[2], max(0, before[3] - 1)] with clamping (evidence: TK08-003, TK08-010)
- When comparison_case is EQUAL (C = D), next_state = [before[0] + 1, before[1], before[2], before[3]] with clamping (evidence: TK08-014)

The effect is unknown when no single branch applies.
