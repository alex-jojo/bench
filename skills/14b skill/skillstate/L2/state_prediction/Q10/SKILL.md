# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [5,0,1,2,3,4] (moves last element to front, shifts others right) (evidence: Q10-009)
- When SPLIT, permutation [2,1,0,3,4,5] (reverses first three, keeps last three) (evidence: Q10-006)
- When BOTH_RIGHT, permutation [0,1,2,4,5,3] (swaps positions 4 and 5, moves 6th to 5th) (evidence: Q10-001)

The effect is unknown when no single branch applies.

## Action "K2"

- When BOTH_LEFT, permutation [0,1,4,3,2,5] (swap positions 2 and 4) (evidence: Q10-002)
- When SPLIT, permutation [0,2,3,4,5,1] (move position 1 to end, shift others left) (evidence: Q10-003)
- When BOTH_RIGHT, permutation [3,0,1,2,4,5] (move position 3 to front) (evidence: Q10-007)

The effect is unknown when no single branch applies.

## Action "K3"

- When both red cards are in positions 4-6 (1-based), swap zero-based positions 1 and 5 (evidence: Q10-004)
- When both red cards are in positions 1-3 (1-based), rotate left by one (permutation [1,2,3,4,5,0]) (evidence: Q10-005)
- When red cards are split between positions 1-3 and 4-6 (1-based), move fifth element (zero-based index 4) to front, followed by first four elements in order, last element remains (permutation [4,0,1,2,3,5]) (evidence: Q10-008)

The effect is unknown when no single branch applies.
