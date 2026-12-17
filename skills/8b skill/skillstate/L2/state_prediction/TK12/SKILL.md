# One-Step State Transitions

## Action "V1"

- When A == B, level_delta: [-1, 0, 0, 0] (evidence: TK12-001)
- When A > B, level_delta: [-1, 0, 1, -1] (evidence: TK12-002)
- When A < B, level_delta: [-1, 0, 1, 0] (evidence: TK12-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting deltas observed for A < B: [-1, 0, 1, 0] (TK12-003) and [0, 0, 1, 0] (TK12-005).

## Action "V2"

- When B < C, delta [0, 0, 1, -1] (evidence: TK12-004)
- When B == C, delta [0, 0, 1, 0] (evidence: TK12-006)
- When B > C, delta [1, -1, 0, -1] (evidence: TK12-009)

The effect is unknown when no single branch applies.

## Action "V3"

- When before[2] == before[3], level_delta: [0, 0, 1, 0] (evidence: TK12-007)
- When before[2] > before[3], level_delta: [0, 1, -1, 0] (evidence: TK12-008)
- When before[2] < before[3], level_delta: [1, 1, -1, 0] (evidence: TK12-010)

The effect is unknown when no single branch applies.
