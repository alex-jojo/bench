# One-Step State Transitions

## Action "V1"

- When comparison_case == 'EQUAL', level_delta: [-1, 1, 0, 0] (evidence: TK11-001)
- When comparison_case == 'HIGH', level_delta: [0, 1, 0, 0] (evidence: TK11-008)
- When comparison_case == 'LOW', level_delta: [1, -1, 0, 1] (evidence: TK11-010)

The effect is unknown when no single branch applies.

### Unresolved

- The rule depends on the comparison_case between tanks A and B, which must be determined from the before state. The exact delta vector is selected based on the comparison_case, as each case has a distinct effect.

## Action "V2"

- When B < C, level_delta (evidence: TK11-003, TK11-007)
- When B == C, level_delta (evidence: TK11-011)
- When B > C, level_delta (evidence: TK11-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims for B > C between TK11-005 and TK11-006. Majority of transitions in TK11-005 show D decreases by 1, while TK11-006's single example shows no change. Prioritize TK11-005's consistent pattern.

## Action "V3"

- When C > D, delta [0, -1, -1, 0] (evidence: TK11-002)
- When C < D, delta [0, +1, 0, 0] (evidence: TK11-009)
- When C == D, delta [0, -1, +1, -1] (evidence: TK11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence for C == D case: TK11-002 claims B increases, but TK11-004 shows B decreases.
