# One-Step State Transitions

## Action "V1"

- When A < B, next_state = [A, B-1, C-1, D] (evidence: TK09-004, TK09-006)
- When A == B, next_state = [A, B, C-1, D] (evidence: TK09-006)
- When A > B, next_state = [A, B-1, C+1, D+1] (evidence: TK09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting delta for A > B between TK09-005 ([0,-1,1,1]) and TK09-009 ([0,0,1,1]) in observed transitions. The rule derived from TK09-005 is prioritized as it aligns with the majority of transitions for A > B.

## Action "V2"

- When B > C, next_state = [max(0, before[0] + 0), max(0, before[1] + 1), max(0, before[2] - 1), max(0, before[3] + 1)] (evidence: TK09-010)
- When B == C, next_state = [max(0, before[0] - 1), max(0, before[1] + 0), max(0, before[2] + 1), max(0, before[3] + 0)] (evidence: TK09-003)
- When B < C, next_state = [max(0, before[0] + 0), max(0, before[1] + 0), max(0, before[2] + 0), max(0, before[3] + 1)] (evidence: TK09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for B > C: TK09-010 and TK09-011 suggest different deltas for C. Training data in TK09-010 shows C decreases by 1, while TK09-011 shows C unchanged. Resolved by selecting TK09-010 as it aligns with observed transitions where B > C and C changes.

## Action "V3"

- When C == D, delta = [-1, -1, 1, 0] (evidence: TK09-001)
- When C < D, delta = [-1, 0, 0, 1] (evidence: TK09-002)
- When C > D, delta = [0, 0, 1, 0] (evidence: TK09-008)

The effect is unknown when no single branch applies.
