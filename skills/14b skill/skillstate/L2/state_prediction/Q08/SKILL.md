# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,1,3,4,5,2] (positions 0 and 1 unchanged, positions 2-5 rotated left by 1) (evidence: Q08-001)
- When SPLIT, permutation [3,1,2,0,4,5] (swap positions 0 and 3) (evidence: Q08-007)
- When BOTH_RIGHT, permutation [4,0,1,2,3,5] (position 4 moves to front, followed by positions 0-3, position 5 unchanged) (evidence: Q08-008)

The effect is unknown when no single branch applies.

## Action "K2"

- When BOTH_RIGHT, permutation (evidence: Q08-002)
- When SPLIT, permutation (evidence: Q08-003)
- When BOTH_LEFT, permutation (evidence: Q08-006)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [0,5,2,3,4,1] (swap positions 2 and 6) (evidence: Q08-004)
- When SPLIT, permutation [5,0,1,2,3,4] (move last blue card to front) (evidence: Q08-009)
- When BOTH_RIGHT, permutation [2,0,1,3,4,5] (rotate first three left) (evidence: Q08-005)

The effect is unknown when no single branch applies.
