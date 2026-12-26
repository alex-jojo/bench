# One-Step State Transitions

## Action "V1"

- When A > B, delta = [-1, 0, -1, 1] (clamped to zero) (evidence: TK02-003)
- When A == B, delta = [1, 0, 0, -1] (clamped to zero) (evidence: TK02-012)
- When A < B, delta = [1, 0, 0, 0] (evidence: TK02-013)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, level_delta = [-1, 0, 0, 0] (unresolved: conflicting transitions show both [-1,0,0,0] and [0,0,0,0] for B > C) (evidence: TK02-004, TK02-008)
- When B < C, level_delta = [-1,1,0,1] (unresolved: conflicting transitions show [-1,1,0,1] and [0,1,0,1] for B < C) (evidence: TK02-006, TK02-011)
- When B == C, level_delta = [0, 0, 1, -1] (evidence: TK02-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for V2 when B > C (deltas [-1,0,0,0] vs [0,0,0,0]) and when B < C (deltas [-1,1,0,1] vs [0,1,0,1])

## Action "V3"

- When C == D, level_delta (evidence: TK02-001)
- When C > D, level_delta (evidence: TK02-010)
- When C < D, level_delta (evidence: TK02-002, TK02-005, TK02-007)

The effect is unknown when no single branch applies.

### Unresolved

- For the condition C < D, there are conflicting rules with deltas [-1,0,-1,0], [-1,0,0,0], and [0,0,-1,0]. No single rule is consistent across all observed transitions for this comparison case.
