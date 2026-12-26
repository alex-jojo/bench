# L1 Skill Library

## Q06-001

When K3 is pressed, if both red cards are in positions 4-6 (BOTH_RIGHT), the last three elements are rotated right by one: positions 4,5,6 become 5,6,4. This is confirmed by all transitions where the red cards are in the second half, and the permutation [0,1,2,4,5,3] consistently moves the original position 3 to 5, 4 to 3, and 5 to 4, achieving a right rotation of the last three elements.

## Q06-002

When K1 is pressed and the two green cards are split (one in the first three positions and one in the last three positions), the fourth and sixth cards (indices 3 and 5) are swapped, while the first three and the fifth card remain unchanged.

## Q06-003

When the action is K1 and the two green cards are in the left half (positions 1-3), apply the permutation [0,2,3,4,5,1] to rearrange the queue. This rule is derived from 10 consistent transitions where green cards were in the left half, and the same permutation consistently moved the second green card to position 5 while preserving the first green card's position in the left half. Counterexamples where the condition is unmet (e.g., green cards in split or right half) are not applicable to this rule, as they fall outside its defined scope. The rule remains valid for the specified condition based on consistent positive examples.

## Q06-004

When K2 is pressed and both blue cards are in the right half (positions 4-6), the permutation swaps the cards at positions 2 and 6, leaving other positions unchanged. The original claim incorrectly identified positions 3-5 as the right half and specified swapping positions 1 and 5, which contradicts the observed data. Counterexamples show that the correct right half is positions 4-6, and the swap involves positions 2 and 6, not 1 and 5. Other cases where the condition is unmet or the swap differs remain unobserved.

## Q06-005

When K2 is pressed and the two blue cards are split (one in positions 1-3 and one in 4-6), the queue is permuted by shifting all elements left by one position with the first element wrapping to the end, resulting in the permutation [1,2,3,4,5,0]. This applies consistently across all observed transitions where the blue cards are split, as the same rearrangement rule is triggered by this condition.

## Q06-006

When the action is K1, the next state is determined by applying the permutation [2, 0, 1, 3, 4, 5] to the before state, swapping the first three elements in a cyclic manner (position 0 becomes 2, position 1 becomes 0, position 2 becomes 1), while leaving the last three elements unchanged. This rule applies unconditionally for K1, as all observed transitions show the same rearrangement regardless of the positions of the inspected green cards (G).

## Q06-007

When the action is K2 and both blue cards are in the first three positions (BOTH_LEFT), the next state is formed by moving the fourth card (original index 3) to the front, followed by the first three cards in their original order, with the last two cards remaining unchanged. This rearrangement applies consistently across all observed examples where the blue cards are in the first half, confirming the rule for this condition.

## Q06-008

When K3 is pressed and the two R cards are in the left half (positions 1-3), the first and fifth cards are swapped, while the rest remain unchanged. This applies when both R cards are in positions 1-3 (zero-based 0-2), triggering the permutation [4,1,2,3,0,5].

## Q06-009

When the action is K3 and the two red cards are in SPLIT positions (one in the left half and one in the right half), the last card in the queue moves to the front, and the remaining cards shift right by one position. This condition separates the positive examples (where SPLIT applies) from counterexamples (where the red cards are in BOTH_LEFT or BOTH_RIGHT). The update is to place the original last card (index 5) at the front, followed by the original cards in order from index 0 to 4, but only when the red cards are split between the halves.
