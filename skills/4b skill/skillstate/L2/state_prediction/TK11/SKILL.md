# One-Step State Transitions

## Action "V1"

- When Compare A and B: EQUAL, delta = [-1, 1, 0, 0] (evidence: TK11-001)
- When Compare A and B: HIGH, delta = [0, 1, 0, 0] (evidence: TK11-008)
- When Compare A and B: LOW, delta = [1, -1, 0, 1] (evidence: TK11-010)

The effect is unknown when no single branch applies.

## Action "V2"

- When comparison_case is LOW, delta [0, -1, 0, 1] (evidence: TK11-003)
- When comparison_case is EQUAL, delta [1, -1, 0, 1] (evidence: TK11-011)
- When comparison_case is HIGH, delta [0, 0, 0, -1] (evidence: TK11-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rule in TK11-006 suggests potential inconsistency when B > C, but its transitions do not align with the delta [0,0,0,-1] described in TK11-005. This discrepancy may indicate an error in TK11-006's training data or a special case not covered by the rule.

## Action "V3"

- When C > D, delta = [0, -1, -1, 0] (evidence: TK11-002, TK11-004)
- When C == D, delta = [0, -1, 1, -1] (evidence: TK11-004)
- When C < D, delta = [0, 1, 0, 0] (evidence: TK11-009)

The effect is unknown when no single branch applies.
