# One-Step State Transitions

## Action "K1"

- When both green cards are in the left half (positions 0-2), permutation [0,2,3,4,5,1] (evidence: Q06-003)
- When both green cards are in the right half (positions 3-5), permutation [0,1,2,5,4,3] (evidence: Q06-002)
- When green cards are split (one in left, one in right), permutation [2,0,1,3,4,5] (evidence: Q06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K1 observed in different cases. The permutation [2,0,1,3,4,5] applies unconditionally in some transitions, while other permutations apply to specific cases. Further training data is required to resolve ambiguity.

## Action "K2"

- When action is K2, permutation (evidence: Q06-004, Q06-005, Q06-007)

The effect is unknown when no single branch applies.

### Unresolved

- The evidence contains conflicting permutations for action K2: [0,5,2,3,4,1] (swap positions 1 and 5), [1,2,3,4,5,0] (left rotation), and [3,0,1,2,4,5] (move position 3 to front). No single permutation consistently explains all observed transitions. The recorded results do not resolve this ambiguity, leaving the correct rearrangement rule indeterminate.

## Action "K3"

- When both R cards in positions 4-6, permutation [0,1,2,4,5,3] (evidence: Q06-001)
- When both R cards in positions 1-3, permutation [5,0,1,2,3,4] (evidence: Q06-009)
- When R cards split between halves, permutation [4,1,2,3,0,5] (evidence: Q06-008)

The effect is unknown when no single branch applies.
