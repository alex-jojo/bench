# One-Step State Transitions

## Action "V1"

- When comparison_case == 'HIGH', level_delta: [-1, 0, -1, 1] (evidence: TK02-003)
- When comparison_case == 'EQUAL', level_delta: [1, 0, 0, -1] (evidence: TK02-003)
- When comparison_case == 'LOW', level_delta: [1, 0, 0, 0] (evidence: TK02-013)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, delta = [0, 0, 0, 0] (evidence: TK02-008)
- When B < C, delta = [0, 1, 0, 1] (evidence: TK02-011)
- When B = C, delta = [-1, 0, 0, 0] (evidence: TK02-004)

The effect is unknown when no single branch applies.

### Unresolved

- For B < C, conflicting deltas [-1,1,0,1] (TK02-006) and [0,1,0,1] (TK02-011) observed in transitions.
- For B = C, conflicting deltas [-1,0,0,0] (TK02-004) and [0,0,1,-1] (TK02-009) observed in transitions.

## Action "V3"

- When C == D, delta = [-1, -1, 1, 0] (evidence: TK02-001)
- When C > D, delta = [0, 0, 1, 0] (evidence: TK02-010)
- When C < D, delta = [-1, 0, -1, 0] (evidence: TK02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for C < D (TK02-005 and TK02-007) are set aside in favor of consistent observed transitions in TK02-002.
