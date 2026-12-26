# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,1,5,3,4,2] (evidence: Q09-002)
- When BOTH_RIGHT, permutation [1,2,3,4,5,0] (evidence: Q09-005)
- When SPLIT, permutation [3,0,1,2,4,5] (evidence: Q09-007)

The effect is unknown when no single branch applies.

## Action "K2"

- When BOTH_LEFT, permutation [0,2,3,4,5,1] (swap positions 1 and 5, move position 2 to 1) (evidence: Q09-003)
- When BOTH_RIGHT, permutation [2,0,1,3,4,5] (rotate first three positions: 2→0, 0→1, 1→2) (evidence: Q09-006)
- When SPLIT, permutation [4,1,2,3,0,5] (swap positions 0 and 4) (evidence: Q09-009)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [4,0,1,2,3,5] (evidence: Q09-008)
- When BOTH_RIGHT, permutation [0,3,2,1,4,5] (evidence: Q09-004)
- When SPLIT, permutation [0,1,3,4,5,2] (evidence: Q09-001)

The effect is unknown when no single branch applies.
