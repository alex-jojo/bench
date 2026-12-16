# L1 Skill Library

## Q12-001

When the action is K3, the next state is obtained by rotating the last three elements of the before state to the right. This is determined by observing that in all transitions, the permutation [0,1,2,4,5,3] consistently swaps positions 3, 4, and 5, moving the element at position 3 to 5, position 4 to 3, and position 5 to 4, regardless of the before state's configuration.

## Q12-002

When action K1 is performed, the next state is the permutation of the before state according to [0,1,3,4,5,2].

## Q12-003

When the action is K2, the next_state is computed by swapping the cards at positions 2 and 5 of the before state. This rule applies unconditionally for K2, as all observed transitions show the same permutation [0,1,5,3,4,2], which swaps positions 2 and 5 regardless of the card colors or their distribution.

## Q12-004

When the action is K1 and the two blue cards are both in the left half (positions 1-3), swap the cards at positions 1 and 3 (indices 1 and 3) in the queue. Otherwise, leave the queue unchanged.

## Q12-005

When the action is K2 and both green cards are in the first three positions (BOTH_LEFT), the next state is the current state rotated left by one. This is determined by checking if both green cards are in positions 0-2, and applying the permutation [1,2,3,4,5,0] to shift all elements left by one, with the first element moving to the end.

## Q12-006

When the action is K3 and both red cards are in the first three positions (BOTH_LEFT), the next state is formed by rotating the first three elements left once, leaving the rest unchanged.

## Q12-007

When the action is K2, the next_state is obtained by permuting the before state with the permutation [3,0,1,2,4,5], which moves the card at position 3 to the front and shifts the first three cards right, leaving the last two positions unchanged.

## Q12-008

When the action K1 is performed, the next state is computed by applying the permutation [4,0,1,2,3,5] to the before state, moving the element at position 4 to position 0 and shifting the elements from positions 0-3 left by one.

## Q12-009

When K3 is pressed, the action swaps the first and last elements of the queue, leaving all other elements unchanged. This applies when both R cards are in the right half (positions 4-6) of the queue, as evidenced by consistent permutation [5,1,2,3,4,0] across all transitions where this condition holds.
