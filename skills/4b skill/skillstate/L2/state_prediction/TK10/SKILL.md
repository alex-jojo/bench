# One-Step State Transitions

## Action "V1"

- When comparison_case == 'HIGH', level_delta = [1, 0, -1, 1] (evidence: TK10-008)
- When comparison_case == 'EQUAL', level_delta = [0, 1, 0, 0] (evidence: TK10-006)
- When comparison_case == 'LOW', level_delta = [0, 1, 0, 1] (evidence: TK10-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for HIGH case between TK10-008 and TK10-009, but TK10-008's transitions are consistent with observed results.

## Action "V2"

- When B > C, delta = [1, -1, 0, -1] (evidence: TK10-007)
- When B == C, delta = [0, -1, 0, 1] (evidence: TK10-002)
- When B < C, delta = [0, 0, 0, 1] (evidence: TK10-004)

The effect is unknown when no single branch applies.

## Action "V3"

- When comparison_case == 'LOW', next_state = [max(0, A + 0), max(0, B + 0), max(0, C - 0), max(0, D - 1)] (evidence: TK10-003)
- When comparison_case == 'HIGH', next_state = [max(0, A + 0), max(0, B + 1), max(0, C - 1), max(0, D + 0)] (evidence: TK10-005)
- When comparison_case == 'EQUAL', next_state = [max(0, A + 1), max(0, B + 1), max(0, C + 0), max(0, D - 1)] (evidence: TK10-010)

The effect is unknown when no single branch applies.
