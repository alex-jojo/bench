# One-Step State Transitions

## Action "V1"

- When A == B, level_delta (evidence: TK12-001)
- When A > B, level_delta (evidence: TK12-002)
- When A < B, level_delta (evidence: TK12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for A < B: TK12-003 (delta [-1, 0, 1, 0]) and TK12-005 (delta [0, 0, 1, 0]) observed in training data. The latter (TK12-005) aligns with the specific transition [0,7,8,3] → [0,7,9,3], but other transitions for A < B (e.g., [5,7,7,4] → [4,7,8,4]) suggest a different delta. This discrepancy indicates unresolved ambiguity in the rule for A < B.

## Action "V2"

- When B > C, delta [1, -1, 0, -1] (evidence: TK12-009)
- When B == C, delta [0, 0, 1, 0] (evidence: TK12-006)
- When B < C, delta [0, 0, 1, -1] (evidence: TK12-004)

The effect is unknown when no single branch applies.

## Action "V3"

- When comparison_case == 'HIGH', level_delta = [0,1,-1,0] (evidence: TK12-008)
- When comparison_case == 'EQUAL', level_delta = [0,0,1,0] (evidence: TK12-007, TK12-008)
- When comparison_case == 'LOW', level_delta = [1,1,-1,0] (evidence: TK12-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting observed transitions exist for 'LOW' case: [5,6,6,9] → [7,8,5,9] (delta [2,2,-1,0]) vs [6,7,6,9] → [7,8,5,9] (delta [1,1,-1,0]). The rule [1,1,-1,0] is derived from TK12-010, but the transition in TK12-008 contradicts this. The observed results take precedence, but the inconsistency suggests unresolved ambiguity in the LOW case.
