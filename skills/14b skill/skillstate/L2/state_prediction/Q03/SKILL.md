# One-Step State Transitions

## Action "K1"

- When both green cards are in positions 0-2 (both_left), permutation [4,0,1,2,3,5] (move position 4 to front, then positions 0-1, then 2-3, 5) (evidence: Q03-008)
- When one green in 0-2 and one in 3-5 (split), permutation [2,1,0,3,4,5] (reverse first three positions) (evidence: Q03-007)
- When both green cards in positions 3-5 (both_right), permutation [0,2,3,4,5,1] (swap positions 2 and 5) (evidence: Q03-002)

The effect is unknown when no single branch applies.

## Action "K2"

- When BOTH_LEFT, permutation [5,0,1,2,3,4] (move last element to front, others shift right) (evidence: Q03-009)
- When SPLIT, permutation [2,0,1,3,4,5] (cycle first three positions) (evidence: Q03-006)
- When BOTH_RIGHT, permutation [0,5,2,3,4,1] (swap first and sixth cards) (evidence: Q03-004)

The effect is unknown when no single branch applies.

## Action "K3"

- When both blue cards are in the left half (positions 1-3), permutation [0,1,4,3,2,5] (swap positions 3 and 5 in 1-based, indices 2 and 4 in zero-based) (evidence: Q03-001)
- When both blue cards are in the right half (positions 4-6), permutation [0,3,2,1,4,5] (swap positions 2 and 4 in 1-based, indices 1 and 3 in zero-based) (evidence: Q03-003)
- When blue cards are split (one in left half, one in right half), permutation [1,2,3,4,5,0] (shift left by one, first card moves to end) (evidence: Q03-005)

The effect is unknown when no single branch applies.
