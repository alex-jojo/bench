# One-Step State Transitions

## Action "V1"

- When A < B, delta = [-1, 0, 0, 0] (clamped at zero) (evidence: TK06-001)
- When A == B, delta = [0, -1, -1, 0] (clamped at zero) (evidence: TK06-002)
- When A > B, delta = [1, 0, -1, 1] (clamped at zero) (evidence: TK06-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, level_delta = [0, 0, 1, -1] (clamped to zero if negative) (evidence: TK06-003)
- When B == C, level_delta = [1, 0, 0, 0] (evidence: TK06-009)
- When B < C, level_delta = [1, 0, -1, -1] (clamped to zero if negative) (evidence: TK06-007)

The effect is unknown when no single branch applies.

### Unresolved

- TK06-004 reports conflicting delta [0,0,1,0] for B > C, but transitions align with [0,0,1,-1] from TK06-003 when clamping is applied

## Action "V3"

- When C > D, level_delta (evidence: TK06-005, TK06-006, TK06-010)
- When C < D, level_delta (evidence: TK06-005, TK06-006, TK06-010)
- When C == D, level_delta (evidence: TK06-005, TK06-006, TK06-010)

The effect is unknown when no single branch applies.
