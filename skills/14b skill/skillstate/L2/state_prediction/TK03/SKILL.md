# One-Step State Transitions

## Action "V1"

- When A < B, add [0,1,0,-1] to each tank, clamping to zero (evidence: TK03-008)
- When A == B, add [1,-1,-1,0] to each tank, clamping to zero (evidence: TK03-010)
- When A > B, add [1,0,0,0] to each tank, clamping to zero (evidence: TK03-011)

The effect is unknown when no single branch applies.

### Unresolved

- No conflicts detected between branches. All comparison cases (LOW, EQUAL, HIGH) are mutually exclusive and fully covered by the three branches. The deltas are consistent with all provided transitions.

## Action "V2"

- When B < C, delta [-1,-1,1,0] in [A,B,C,D] order (evidence: TK03-001)
- When B == C, delta [-1,0,-1,0] in [A,B,C,D] order (evidence: TK03-002)
- When B > C, delta [0,0,0,1] in [A,B,C,D] order (evidence: TK03-007)

The effect is unknown when no single branch applies.

### Unresolved

- TK03-004's transition for B < C shows delta [-1,0,1,0] conflicting with majority rule [-1,-1,1,0]

## Action "V3"

- When C == D, delta = [-1, 0, -1, 0] (evidence: TK03-003)
- When C < D, delta = [-1, 1, 1, 0] (evidence: TK03-005)
- When C > D, delta = [0, 0, -1, 0] (evidence: TK03-006)

The effect is unknown when no single branch applies.

### Unresolved

- For the case where C == D, there is conflicting evidence between [-1, 0, -1, 0] (TK03-003) and [0, 0, -1, 0] (TK03-006). The observed transitions for C == D in TK03-003 consistently show the [-1, 0, -1, 0] delta, but TK03-006's rule for C >= D (which includes C == D) suggests [0, 0, -1, 0]. This conflict requires further clarification to determine the correct delta for C == D.
