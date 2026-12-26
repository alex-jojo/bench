# One-Step State Transitions

## Action "V1"

- When A == B, delta = [-1, 1, 0, 0] in [A, B, C, D] order (evidence: TK11-001)
- When A > B, delta = [0, 1, 0, 0] in [A, B, C, D] order (evidence: TK11-008)
- When A < B, delta = [1, -1, 0, 1] in [A, B, C, D] order (evidence: TK11-010)

The effect is unknown when no single branch applies.

## Action "V2"

- When B < C, [A, B-1, C, D+1] clamped to zero (evidence: TK11-003)
- When B > C, [A, B, C, D-1] (evidence: TK11-005)
- When B == C, [A+1, B-1, C, D+1] (evidence: TK11-011)

The effect is unknown when no single branch applies.

## Action "V3"

- When C > D, level_delta=[0,-1,-1,0] (evidence: TK11-002)
- When C == D, level_delta=[0,-1,1,-1] (evidence: TK11-004)
- When C < D, level_delta=[0,1,0,0] (evidence: TK11-009)

The effect is unknown when no single branch applies.
