# One-Step State Transitions

## Action "K1"

- When both red cards in positions 1-3, rotate last three elements left once (evidence: Q11-001)
- When split red cards (one in 1-3, one in 4-6), rotate first three elements left by two positions (evidence: Q11-007)
- When both red cards in positions 4-6, swap positions 2 and 5 (1-based) (evidence: Q11-005)

The effect is unknown when no single branch applies.

### Unresolved

- Ambiguity in case determination: The correct permutation depends on the relative positions of the red cards (BOTH_LEFT, SPLIT, BOTH_RIGHT), which requires inspecting the current state. The training data provides distinct rules for each case, but the current input does not specify the case.

## Action "K2"

- When action == 'K2', permutation (evidence: Q11-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 exist (Q11-002, Q11-006, Q11-009). The left rotation (Q11-006) applies to all observed transitions, while other rules depend on unverified conditions (split green cards, both greens in left half). Cross_feedback examples show uncertainty in cases where conditions are not met, but the left rotation pattern is consistent across 12 in_bucket transitions.

## Action "K3"

- When both blue cards in positions 4-6 (right half), apply permutation [0,1,5,3,4,2] (evidence: Q11-003)
- When both blue cards in positions 1-3 (left half), apply permutation [3,1,2,0,4,5] (evidence: Q11-008)
- When blue cards are split (one in each half), apply permutation [0,2,3,4,5,1] (evidence: Q11-004)

The effect is unknown when no single branch applies.

### Unresolved

- The exact condition for the split scenario (SPLIT) is not explicitly stated in the training data, leading to uncertainty about the applicability of the permutation [0,2,3,4,5,1] in all cases where blue cards are split.
