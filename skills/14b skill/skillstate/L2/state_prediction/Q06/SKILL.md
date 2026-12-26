# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, [0,2,3,4,5,1] (evidence: Q06-003)
- When SPLIT, [0,1,2,5,4,3] (evidence: Q06-002)
- When BOTH_RIGHT, [2,0,1,3,4,5] (evidence: Q06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for K1 under different branch conditions (SPLIT and BOTH_RIGHT) suggest that the rules are not consistent across all observed data. The rule for SPLIT swaps positions 3 and 5, while the rule for BOTH_RIGHT cycles the first three and leaves the last three unchanged. These effects are mutually exclusive based on the branch, but the observed transitions show that the same action can have different effects depending on the state, which is allowed. However, the Q06-006 rule claims an unconditional application, which conflicts with the branch-specific rules. This indicates potential inconsistencies in the training data or an incomplete rule set.

## Action "K2"

- When BOTH_LEFT, permutation [3,0,1,2,4,5] (move original index 3 to front, followed by first three cards, last two unchanged) (evidence: Q06-007)
- When SPLIT, permutation [1,2,3,4,5,0] (shift left with wrap) (evidence: Q06-005)
- When BOTH_RIGHT, permutation [0,5,2,3,4,1] (swap positions 2 and 6) (evidence: Q06-004)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_RIGHT, permutation [0,1,2,4,5,3] (rotate last three right) (evidence: Q06-001)
- When BOTH_LEFT, permutation [4,1,2,3,0,5] (swap first and fifth) (evidence: Q06-008)
- When SPLIT, permutation [5,0,1,2,3,4] (rotate all right with last to front) (evidence: Q06-009)

The effect is unknown when no single branch applies.
