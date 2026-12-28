# One-Step State Transitions

## Action "V1"

- When A > B, delta = [1, 0, -1, 1] (evidence: TK06-001, TK06-008)
- When A = B, delta = [0, -1, -1, 0] (evidence: TK06-002)
- When A < B, delta = [-1, 0, 0, 0] (evidence: TK06-001)

The effect is unknown when no single branch applies.

## Action "V2"

- When before[B] > before[C], next_state = [max(0, before[A] + 0), max(0, before[B] + 0), max(0, before[C] + 1), max(0, before[D] - 1)] (evidence: TK06-009)
- When before[B] == before[C], next_state = [max(0, before[A] + 1), max(0, before[B] + 0), max(0, before[C] + 0), max(0, before[D] + 0)] (evidence: TK06-009)
- When before[B] < before[C], next_state = [max(0, before[A] + 1), max(0, before[B] + 0), max(0, before[C] - 1), max(0, before[D] - 1)] (evidence: TK06-009)

The effect is unknown when no single branch applies.

## Action "V3"

- When comparison_case == 'HIGH', next_state = [max(0, A + 0), max(0, B + 1), max(0, C - 1), max(0, D + 1)] (evidence: TK06-005)
- When comparison_case == 'LOW', next_state = [max(0, A + 0), max(0, B + 1), max(0, C + 0), max(0, D - 1)] (evidence: TK06-006)
- When comparison_case == 'EQUAL', next_state = [max(0, A + 1), max(0, B + 0), max(0, C + 0), max(0, D + 0)] (evidence: TK06-010)

The effect is unknown when no single branch applies.
