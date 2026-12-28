# One-Step State Transitions

## Action "V1"

- When A < B, delta = [0, 1, 0, -1] (evidence: TK03-008)
- When A == B, delta = [1, -1, -1, 0] (evidence: TK03-010)
- When A > B, delta = [1, 0, 0, 0] (evidence: TK03-011)

The effect is unknown when no single branch applies.

## Action "V2"

- When B < C, level_delta (evidence: TK03-001, TK03-004)
- When B = C, level_delta (evidence: TK03-002)
- When B > C, level_delta (evidence: TK03-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting delta vectors for B < C between TK03-001 and TK03-004, but TK03-001's transitions are consistent across multiple cases.

## Action "V3"

- When C < D, delta = [-1, 1, 1, 0] (evidence: TK03-005)
- When C >= D, delta = [-1, 0, -1, 0] (evidence: TK03-003, TK03-005)

The effect is unknown when no single branch applies.
