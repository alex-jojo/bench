# One-Step State Transitions

## Action "V1"

- When comparison_case == 'HIGH', level_delta [0,1,0,0] (evidence: TK08-012)
- When comparison_case == 'EQUAL', level_delta [1,-1,-1,0] (evidence: TK08-013)
- When comparison_case == 'LOW', level_delta [0,-1,0,1] (evidence: TK08-008)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, delta [-1, +1, -1, 0] (evidence: TK08-005, TK08-011)
- When B == C, delta [-1, -1, 0, 0] (evidence: TK08-001)
- When B < C, delta [0, -1, 0, 0] (evidence: TK08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for B > C in buckets TK08-005 and TK08-006 were resolved by verifying transitions, confirming delta [-1, +1, -1, 0] as consistent across all cases.

## Action "V3"

- When before[2] < before[3], next_state = [max(0, before[0]-1), before[1], max(0, before[2]-1), before[3]+1] (evidence: TK08-002, TK08-004)
- When before[2] == before[3], next_state = [before[0]+1, before[1], before[2], before[3]] (evidence: TK08-014)
- When before[2] > before[3], next_state = [max(0, before[0]-1), before[1], before[2], max(0, before[3]-1)] (evidence: TK08-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty for C > D: Conflicting evidence exists between transitions. Some transitions indicate a delta of [-1, 0, 0, -1], while others suggest [0, 0, 0, -1].
