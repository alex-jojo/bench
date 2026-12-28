# One-Step State Transitions

## Action "V1"

- When A < B (LOW), delta [-1, 1, -1, 0] (evidence: TK01-002)
- When A = B (EQUAL), delta [0, 1, 0, 0] (evidence: TK01-006)
- When A > B (HIGH), delta [1, 0, 1, 0] (evidence: TK01-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When B < C, delta = [0, -1, 1, -1] (evidence: TK01-003)
- When B = C, delta = [0, 0, 1, 0] (evidence: TK01-005)
- When B > C, delta = [0, 1, 0, 1] (evidence: TK01-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When C < D, delta = [-1, 0, -1, 1] (evidence: TK01-001)
- When C = D, delta = [0, 0, 0, 1] (evidence: TK01-004)
- When C > D, delta = [1, 0, 1, 0] (evidence: TK01-009)

The effect is unknown when no single branch applies.
