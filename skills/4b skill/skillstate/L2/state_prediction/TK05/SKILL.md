# One-Step State Transitions

## Action "V1"

- When before[A] == before[B], delta = [-1, 0, 0, 0] (evidence: TK05-001)
- When before[A] < before[B], delta = [-1, 0, 1, 0] (evidence: TK05-003)
- When before[A] > before[B], delta = [-1, 1, 0, 1] (evidence: TK05-004)

The effect is unknown when no single branch applies.

## Action "V2"

- When comparison_case == 'EQUAL', level_delta = [-1, 0, 1, -1] (evidence: TK05-002)
- When comparison_case == 'LOW', level_delta = [1, 0, 1, 0] (evidence: TK05-010)
- When comparison_case == 'HIGH', level_delta = [0, 0, 1, 0] (evidence: TK05-009)

The effect is unknown when no single branch applies.

## Action "V3"

- When comparison_case == 'HIGH', level_delta = [0, -1, 0, -1] (evidence: TK05-005)
- When comparison_case == 'LOW', level_delta = [0, -1, 1, 1] (evidence: TK05-007)
- When comparison_case == 'EQUAL', level_delta = [0, 0, 0, 1] (evidence: TK05-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for comparison_case 'HIGH': TK05-005 and TK05-006 provide inconsistent deltas [0,-1,0,-1] vs [0,-1,0,0]. Observed transitions in TK05-005 consistently show delta [0,-1,0,-1] for C > D, while TK05-006's transitions for C > D show delta [0,-1,0,0].
