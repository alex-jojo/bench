# One-Step State Transitions

## Action "V1"

- When A == B, delta = [-1, 0, 1, 0] in [A, B, C, D] order (evidence: TK04-001)
- When A < B, delta = [0, 1, 0, 0] in [A, B, C, D] order (evidence: TK04-005)
- When A > B, delta = [1, 0, -1, 1] in [A, B, C, D] order (evidence: TK04-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When before[1] < before[2], next_state[i] = max(0, before[i] + [0,0,0,1][i]) (evidence: TK04-003)
- When before[1] == before[2], next_state[i] = max(0, before[i] + [0,1,1,0][i]) (evidence: TK04-006)
- When before[1] > before[2], next_state[i] = max(0, before[i] + [1,-1,1,0][i]) (evidence: TK04-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When /before/2 > /before/3, [0,-1,0,1] (evidence: TK04-002)
- When /before/2 == /before/3, [0,0,0,1] (evidence: TK04-004)
- When /before/2 < /before/3, [1,0,1,-1] (evidence: TK04-009)

The effect is unknown when no single branch applies.
