# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [3,0,1,2,4,5] (moves position 3 to front, shifts first three positions, leaves last two unchanged) (evidence: Q07-007)
- When BOTH_RIGHT, permutation [0,3,2,1,4,5] (swaps positions 1 and 3, leaves others unchanged) (evidence: Q07-005)
- When SPLIT, permutation [0,1,3,4,5,2] (rotates last four elements, keeps first two unchanged) (evidence: Q07-002)

The effect is unknown when no single branch applies.

## Action "K2"

- When BOTH_LEFT, permutation [4,1,2,3,0,5] (evidence: Q07-009)
- When BOTH_RIGHT, permutation [0,2,3,4,5,1] (evidence: Q07-004)
- When SPLIT, permutation [4,0,1,2,3,5] (evidence: Q07-008)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [1,2,3,4,5,0] in the original state where both green cards are in positions 1-3 (indices 0-2) (evidence: Q07-006)
- When BOTH_RIGHT, permutation [0,1,2,4,5,3] in the original state where both green cards are in positions 4-6 (indices 3-5) (evidence: Q07-001)
- When SPLIT, permutation [0,1,5,3,4,2] in the original state where green cards are split between positions 1-3 and 4-6 (evidence: Q07-003)

The effect is unknown when no single branch applies.
