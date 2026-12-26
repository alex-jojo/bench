# One-Step State Transitions

## Action "V1"

- When A < B, level_delta (evidence: TK01-002, TK01-006, TK01-008)
- When A == B, level_delta (evidence: TK01-002, TK01-006, TK01-008)
- When A > B, level_delta (evidence: TK01-002, TK01-006, TK01-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When before[1] < before[2], next_state = [max(0, before[0] + 0), max(0, before[1] - 1), max(0, before[2] + 1), max(0, before[3] - 1)] (evidence: TK01-003)
- When before[1] == before[2], next_state = [max(0, before[0] + 0), max(0, before[1] + 0), max(0, before[2] + 1), max(0, before[3] + 0)] (evidence: TK01-005)
- When before[1] > before[2], next_state = [max(0, before[0] + 0), max(0, before[1] + 1), max(0, before[2] + 0), max(0, before[3] + 1)] (evidence: TK01-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When before[2] < before[3], next_state[i] = max(0, before[i] + [-1, 0, -1, 1][i]) (evidence: TK01-001)
- When before[2] == before[3], next_state[i] = max(0, before[i] + [0, 0, 0, 1][i]) (evidence: TK01-004)
- When before[2] > before[3], next_state[i] = max(0, before[i] + [1, 0, 1, 0][i]) (evidence: TK01-009)

The effect is unknown when no single branch applies.
