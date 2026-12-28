# One-Step State Transitions

## Action "V1"

- When before[A] == before[B], next_state = [max(0, before[A] - 1), before[B], max(0, before[C] + 1), before[D]] (evidence: TK04-001)
- When before[A] < before[B], next_state = [before[A], max(0, before[B] + 1), before[C], before[D]] (evidence: TK04-005)
- When before[A] > before[B], next_state = [max(0, before[A] + 1), before[B], max(0, before[C] - 1), max(0, before[D] + 1)] (evidence: TK04-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When comparison_case == 'LOW', delta = [0, 0, 0, 1] (evidence: TK04-003, TK04-006, TK04-007)
- When comparison_case == 'EQUAL', delta = [0, 1, 1, 0] (evidence: TK04-006, TK04-007)
- When comparison_case == 'HIGH', delta = [1, -1, 1, 0] (evidence: TK04-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When comparison_case == 'LOW' (C < D), level_delta = [1, 0, 1, -1] (evidence: TK04-004, TK04-009)
- When comparison_case == 'EQUAL' (C = D), level_delta = [0, 0, 0, 1] (evidence: TK04-004)
- When comparison_case == 'HIGH' (C > D), level_delta = [0, -1, 0, 1] (evidence: TK04-002, TK04-004, TK04-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in TK04-009 for EQUAL case (delta [0,-1,0,1] vs [0,0,0,1] from TK04-004) resolved by observed transitions in TK04-004 for EQUAL case.
