# One-Step State Transitions

## Action "V1"

- When A < B, delta [-1, 1, -1, 0] (evidence: TK01-002)
- When A == B, delta [0, 1, 0, 0] (evidence: TK01-006)
- When A > B, delta [1, 0, 1, 0] (evidence: TK01-008)

The effect is unknown when no single branch applies.

### Unresolved

- The rule's exact application requires determining the comparison case between tanks A and B, which depends on the input state. The rule is conditional and cannot be represented as a single delta vector without context.

## Action "V2"

- When B > C, delta [0,1,0,1] (evidence: TK01-007)
- When B == C, delta [0,0,1,0] (evidence: TK01-005, TK01-007)
- When B < C, delta [0,-1,1,-1] (evidence: TK01-003, TK01-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When C < D, level_delta: [-1, 0, -1, 1] (evidence: TK01-001)
- When C == D, level_delta: [0, 0, 0, 1] (evidence: TK01-004)
- When C > D, level_delta: [1, 0, 1, 0] (evidence: TK01-009)

The effect is unknown when no single branch applies.
