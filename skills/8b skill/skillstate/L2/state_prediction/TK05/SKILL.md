# One-Step State Transitions

## Action "V1"

- When A == B, A decreases by 1, others unchanged (evidence: TK05-001)
- When A < B, A decreases by 1, C increases by 1, others unchanged (evidence: TK05-003)
- When A > B, A decreases by 1, B increases by 1, D increases by 1, C unchanged (evidence: TK05-004)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, level_delta: [0, 0, 1, 0] (evidence: TK05-009)
- When B == C, level_delta: [-1, 0, 1, -1] (evidence: TK05-002)
- When B < C, level_delta: [1, 0, 1, 0] (evidence: TK05-010)

The effect is unknown when no single branch applies.

## Action "V3"

- When before[C] > before[D], next_state[A] = before[A], next_state[B] = before[B] - 1, next_state[C] = before[C], next_state[D] = before[D] - 1 (evidence: TK05-005)
- When before[C] < before[D], next_state[A] = before[A], next_state[B] = before[B] - 1, next_state[C] = before[C] + 1, next_state[D] = before[D] + 1 (evidence: TK05-007)
- When before[C] == before[D], next_state[A] = before[A], next_state[B] = before[B] - 1, next_state[C] = before[C], next_state[D] = before[D] + 1 (evidence: TK05-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence for C == D: TK05-008 specifies D increases by 1, while TK05-007 implies D decreases by 1 when C > D. No single rule resolves all cases without ambiguity.
