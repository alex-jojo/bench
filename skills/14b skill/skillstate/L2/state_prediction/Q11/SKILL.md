# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,1,2,4,5,3] (rotate last three elements: positions 4→5, 5→3, 3→4) (evidence: Q11-001)
- When BOTH_RIGHT, permutation [0,4,2,3,1,5] (swap positions 2 and 5) (evidence: Q11-005)
- When SPLIT, permutation [2,0,1,3,4,5] (rotate first three left by one) (evidence: Q11-007)

The effect is unknown when no single branch applies.

## Action "K2"

- When SPLIT, permutation [0,1,2,5,4,3] (evidence: Q11-002)
- When BOTH_RIGHT, permutation [1,2,3,4,5,0] (evidence: Q11-006)
- When BOTH_LEFT, permutation [5,0,1,2,3,4] (evidence: Q11-009)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [3,1,2,0,4,5] (swap positions 0 and 3, keep 1-2, 4-5) (evidence: Q11-008)
- When SPLIT, permutation [0,2,3,4,5,1] (move position 1 to 5, shift others right) (evidence: Q11-004)
- When BOTH_RIGHT, permutation [0,1,5,3,4,2] (swap positions 2 and 5, keep 0-1, 3-4) (evidence: Q11-003)

The effect is unknown when no single branch applies.
