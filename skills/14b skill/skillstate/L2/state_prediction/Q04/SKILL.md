# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,1,2,4,5,3] (positions 4-6 rotated left) (evidence: Q04-001)
- When SPLIT, permutation [0,1,3,4,5,2] (swap positions 3 and 6) (evidence: Q04-003)
- When BOTH_RIGHT, permutation [5,1,2,3,4,0] (swap positions 0 and 5) (evidence: Q04-009)

The effect is unknown when no single branch applies.

## Action "K2"

- When split, :{ (evidence: Q04-004, Q04-006, Q04-008)
- When BOTH_LEFT, :{ (evidence: Q04-004, Q04-006, Q04-008)
- When BOTH_RIGHT, :{ (evidence: Q04-004, Q04-006, Q04-008)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [2,0,1,3,4,5] (swap first three positions: [2,0,1]) (evidence: Q04-007)
- When BOTH_RIGHT, permutation [0,2,3,4,5,1] (move position 1 to 5 and position 5 to 1) (evidence: Q04-005)
- When SPLIT, permutation [0,1,2,5,4,3] (swap positions 3 and 5) (evidence: Q04-002)

The effect is unknown when no single branch applies.
