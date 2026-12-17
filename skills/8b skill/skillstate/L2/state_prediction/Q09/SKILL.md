# One-Step State Transitions

## Action "K1"

- When both_left, permutation [0,1,5,3,4,2] (evidence: Q09-002)
- When both_right, permutation [1,2,3,4,5,0] (evidence: Q09-005)
- When split, permutation [3,0,1,2,4,5] (evidence: Q09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for K1 exist across different branches. The training data does not conclusively resolve which permutation applies to all branches, leading to ambiguity.

## Action "K2"

- When both blue cards are in positions 1-3, apply permutation [0,2,3,4,5,1] (evidence: Q09-003)
- When both blue cards are in positions 4-6, apply permutation [0,1,2,3,5,4] (evidence: Q09-003)
- When blue cards are split, apply permutation [4,1,2,3,0,5] (evidence: Q09-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules apply depending on blue card positions. The permutation [0,2,3,4,5,1] works for both-left scenarios, [4,1,2,3,0,5] for split scenarios, and [0,1,2,3,5,4] for both-right. No single rule consistently explains all observed transitions without context.

## Action "K3"

- When both green cards in left half (positions 0-2), permutation [4,0,1,2,3,5] (evidence: Q09-008)
- When both green cards in right half (positions 3-5), permutation [0,3,2,1,4,5] (evidence: Q09-004)
- When split green cards (one in left, one in right), permutation [0,1,3,4,5,2] (evidence: Q09-001)

The effect is unknown when no single branch applies.

### Unresolved

- The rule requires conditional logic based on the positions of the green cards, which cannot be fully represented in a single permutation. The JSON schema format necessitates a single permutation, but the correct transformation depends on the specific arrangement of green cards in the queue.
