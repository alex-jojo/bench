# One-Step State Transitions

## Action "K1"

- When action == 'K1', permutation [5,0,1,2,3,4] (evidence: Q10-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules Q10-001 and Q10-006 suggest conditional behavior based on G card positions, but Q10-009's unconditionally applied permutation [5,0,1,2,3,4] matches all observed transitions. The conditional rules have inconsistent application and counterexamples, so the unconditioned permutation is preferred.

## Action "K2"

- When both blue cards in positions 4-6, permutation [3,0,1,2,4,5] (evidence: Q10-007)
- When both blue cards in positions 1-3, permutation [0,1,4,3,2,5] (evidence: Q10-002)
- When blue cards split, permutation [0,2,3,4,5,1] (evidence: Q10-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for K2 apply under different conditions (both blue cards in left/right halves or split). The exact rule depends on the positions of blue cards, but the training data does not clarify the precise condition for each permutation.

## Action "K3"

- When both_red_in_right_half, permutation [0,5,2,3,4,1] (evidence: Q10-004)
- When split_red, permutation [4,0,1,2,3,5] (evidence: Q10-008)
- When both_red_in_left_half, permutation [1,2,3,4,5,0] (evidence: Q10-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for K3 observed across different Red card positions. No single permutation matches all transitions without conditional branching.
