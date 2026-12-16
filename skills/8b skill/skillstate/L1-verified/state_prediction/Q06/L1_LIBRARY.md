# L1 Skill Library

## Q06-001

When the action is K3 and both R cards are in the right half (positions 4-6), the next state is obtained by applying the permutation [0,1,2,4,5,3], which swaps the last three elements of the queue.

## Q06-002

When the action is K1, the next_state is obtained by swapping the two green cards with the middle two positions in the before state, depending on their initial arrangement (both left, both right, or split).

## Q06-003

When the action is K1 and the two Green cards are both in the left half (positions 0-2), the next state is obtained by permuting the queue with the fixed rearrangement [0,2,3,4,5,1].

## Q06-004

When action K2 is performed, the permutation swaps positions 2 and 6, leaving other positions unchanged. This rule consistently transforms the queue by exchanging the second and sixth cards, ensuring the two blue cards (inspected by K2) are rearranged according to this pattern. The original claim of a left rotation or swapping positions 1 and 5 was incorrect; the correct behavior is a direct swap of positions 2 and 6, verified across all observed transitions and counterexamples.

## Q06-005

When the action is K2, the next state is a left rotation of the current state by one position. This is determined by the permutation [1,2,3,4,5,0], which shifts each element to the left, moving the last element to the front. The condition is that the action is K2, and the rearrangement is always applied regardless of the positions of the inspected color B, as all observed transitions exhibit this consistent permutation.

## Q06-006

When the action is K1, the next state is computed by applying the permutation [2,0,1,3,4,5] to the before state, moving the third element to the front, the first element to the second position, the second element to the third, and leaving the rest unchanged. This rule applies unconditionally for K1 based on the observed consistent pattern across all transitions.

## Q06-007

When the action is K2, the next state is computed by applying the permutation [3,0,1,2,4,5] to the before state, moving the element at position 3 to the front, shifting elements 0-2 right by one, and leaving positions 4 and 5 unchanged.

## Q06-008

When the action is K3, the next state is computed by swapping the cards at positions 0 and 4 in the before state. This is a fixed permutation [4,1,2,3,0,5] that always applies regardless of the before state's contents. The rule is unconditional and directly swaps these two positions, consistent across all observed transitions.

## Q06-009

When the action is K3, the next_state is obtained by moving the last card to the front, shifting the rest right. This is determined by the permutation [5,0,1,2,3,4], which consistently applies to all observed transitions regardless of the specific card colors or positions, as the rearrangement rule for K3 is fixed.
