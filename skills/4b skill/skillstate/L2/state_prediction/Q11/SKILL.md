# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation (evidence: Q11-001, Q11-007)
- When BOTH_RIGHT, permutation (evidence: Q11-005)
- When SPLIT, permutation (evidence: Q11-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for BOTH_LEFT: Q11-001 (swap 3-5) and Q11-007 (rotate first three) are incompatible. No single rule can be derived without resolving the contradiction.
- Q11-005's permutation [0,4,2,3,1,5] for RIGHT_HALF is inconsistent with cross-feedback counterexamples, making its applicability uncertain.

## Action "K2"

- When both green cards are in the right half (positions 4-6) or split (one in each half), permutation [0,1,2,5,4,3] (evidence: Q11-002)
- When both green cards are in the left half (positions 1-3), permutation [5,0,1,2,3,4] (evidence: Q11-009)
- When otherwise, permutation [1,2,3,4,5,0] (evidence: Q11-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations observed for K2 when green cards are in the right half (Q11-002: [0,1,2,5,4,3] vs Q11-006: [1,2,3,4,5,0])
- Ambiguity in determining the correct rule when green cards are in split (neither left nor right half)

## Action "K3"

- When color is B, permutation (evidence: Q11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 action: Q11-003 (B card swap on halves), Q11-004 (fixed permutation), and Q11-008 (swap 0/3 and move B cards) are incompatible. Training data shows inconsistent permutations for the same action, leading to unresolved ambiguity in the correct rule.
