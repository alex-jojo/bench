# One-Step State Transitions

## Action "V1"

- When A < B, level_delta (evidence: TK10-001)
- When A == B, level_delta (evidence: TK10-006)
- When A > B, level_delta (evidence: TK10-008)

The effect is unknown when no single branch applies.

### Unresolved

- TK10-009

## Action "V2"

- When B == C, delta [0,-1,0,1] (evidence: TK10-002, TK10-004)
- When B < C, delta [0,0,0,1] (evidence: TK10-004)
- When B > C, delta [1,-1,0,-1] (evidence: TK10-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When C < D, delta [0,0,0,-1] (evidence: TK10-003)
- When C > D, delta [0,1,-1,0] (evidence: TK10-005)
- When C == D, delta [1,1,0,-1] (evidence: TK10-010)

The effect is unknown when no single branch applies.
