# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,4,2,3,1,5] (swap positions 1 and 4) (evidence: Q02-005)
- When BOTH_RIGHT, permutation [0,1,3,4,5,2] (move position 5 to 5, position 2 to 3) (evidence: Q02-002)
- When SPLIT, permutation [3,0,1,2,4,5] (move position 3 to 0, then positions 0-2, then 4-5) (evidence: Q02-007)

The effect is unknown when no single branch applies.

## Action "K2"

- When BOTH_LEFT, permutation [0,2,3,4,5,1] (evidence: Q02-004)
- When SPLIT, permutation [0,1,5,3,4,2] (evidence: Q02-003)
- When BOTH_RIGHT, permutation [4,0,1,2,3,5] (evidence: Q02-009)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [2,0,1,3,4,5] (swap first three cards: positions 0→2, 1→0, 2→1; leave last three unchanged) (evidence: Q02-006)
- When BOTH_RIGHT, permutation [3,1,2,0,4,5] (swap positions 0 and 3; leave others unchanged) (evidence: Q02-008)
- When SPLIT, permutation [0,1,2,4,5,3] (rotate last three cards left: positions 3→4, 4→5, 5→3) (evidence: Q02-001)

The effect is unknown when no single branch applies.
