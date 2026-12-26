# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,3,2,1,4,5] (swap positions 1 and 3) (evidence: Q12-004)
- When BOTH_RIGHT, permutation [0,1,3,4,5,2] (rotate positions 2-5 forward) (evidence: Q12-002)
- When SPLIT, permutation [4,0,1,2,3,5] (move position 4 to front, shift others) (evidence: Q12-008)

The effect is unknown when no single branch applies.

## Action "K2"

- When the two green cards are split (one in positions 0-2 and one in 3-5), permutation [0,1,5,3,4,2] (swaps positions 2 and 5) (evidence: Q12-003)
- When the two green cards are in the left half (positions 0-2), permutation [1,2,3,4,5,0] (rotates left by one) (evidence: Q12-005)
- When the two green cards are in the right half (positions 3-5), permutation [3,0,1,2,4,5] (moves position 3 to front) (evidence: Q12-007)

The effect is unknown when no single branch applies.

## Action "K3"

- When BOTH_LEFT, permutation [2,0,1,3,4,5] for both red cards in positions 1-3 (evidence: Q12-006)
- When BOTH_RIGHT, permutation [5,1,2,3,4,0] for both red cards in positions 4-6 (evidence: Q12-009)
- When SPLIT, permutation [0,1,2,4,5,3] for split red cards (evidence: Q12-001)

The effect is unknown when no single branch applies.
