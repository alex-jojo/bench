# One-Step State Transitions

## Action "V1"

- When comparison_case == 'LOW', level_delta [-1, 0, 0, 0] (evidence: TK06-001)
- When comparison_case == 'EQUAL', level_delta [0, -1, -1, 0] (evidence: TK06-002)
- When comparison_case == 'HIGH', level_delta [1, 0, -1, 1] (evidence: TK06-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, A:0, B:0, C:+1, D:-1 (evidence: TK06-003)
- When B == C, A:+1, B:0, C:0, D:0 (evidence: TK06-009)
- When B < C, A:+1, B:0, C:-1, D:-1 (evidence: TK06-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When C > D, level_delta [0,1,-1,1] (evidence: TK06-005)
- When C < D, level_delta [0,1,0,-1] (evidence: TK06-006)
- When C == D, level_delta [1,0,0,0] (evidence: TK06-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for C == D: TK06-006 suggests B+1/D-1, TK06-010 suggests A+1. Transitions in TK06-006 with C == D show inconsistent deltas.
