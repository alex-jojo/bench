# One-Step State Transitions

## Action "V1"

- When before[0] == before[1], next_state = [max(0, before[0] - 1), before[1], before[2], before[3]] (evidence: TK12-001)
- When before[0] > before[1], next_state = [max(0, before[0] - 1), before[1], max(0, before[2] + 1), max(0, before[3] - 1)] (evidence: TK12-002)
- When before[0] < before[1], next_state = [max(0, before[0] - 1), before[1], max(0, before[2] + 1), before[3]] (evidence: TK12-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rule for LOW case (A < B): TK12-005 claims delta [0,0,1,0] for A < B, but TK12-003's transitions consistently show delta [-1,0,1,0]. TK12-005's single example may be an outlier or error. The rule table uses TK12-003's consistent pattern for LOW, but uncertainty remains about TK12-005's validity.

## Action "V2"

- When B < C, level_delta (evidence: TK12-004, TK12-009, TK12-006)
- When B == C, level_delta (evidence: TK12-004, TK12-009, TK12-006)
- When B > C, level_delta (evidence: TK12-004, TK12-009, TK12-006)

The effect is unknown when no single branch applies.

## Action "V3"

- When C == D, level_delta [0,0,1,0] (evidence: TK12-007)
- When C > D, level_delta [0,1,-1,0] (evidence: TK12-008)
- When C < D, level_delta [1,1,-1,0] (evidence: TK12-010)

The effect is unknown when no single branch applies.
