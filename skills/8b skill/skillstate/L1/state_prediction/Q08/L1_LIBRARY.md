# L1 Skill Library

## Q08-001

When action K1 is performed and both green cards are in the first three positions (BOTH_LEFT), the next state is computed by applying the permutation [0,1,3,4,5,2], which moves the second green card from position 2 to 5 while keeping the first green card in position 1. Other configurations are not specified here.

## Q08-002

When the action is K2, the next_state is the before_state with the cards at positions 2 and 4 swapped.

## Q08-003

When the action is K2 and the two red cards are split (one in the first three positions and one in the last three positions), the next state is obtained by applying the permutation [0, 2, 3, 4, 5, 1] to the before state.

## Q08-004

When the action is K3 and the two blue cards are in positions 0-2 (BOTH_LEFT), the next state is obtained by swapping the cards at positions 1 and 5.

## Q08-005

When the action is K3 and both blue cards are in the second half (positions 3-5), the next state is obtained by rotating the first three elements of the queue using permutation [2,0,1,3,4,5].

## Q08-006

When the action is K2, the next_state is a permutation where the element at original index 3 moves to position 0, and elements at positions 0, 1, 2 shift left to positions 1, 2, 3, while positions 4 and 5 remain unchanged. This rule applies unconditionally for K2 based on the consistent pattern observed across all transitions.

## Q08-007

When applying action K1, if the green cards are split (one in each half of the queue), swap the elements at positions 0 and 3; otherwise, leave the state unchanged.

## Q08-008

When the action is K1, the next_state is obtained by applying the permutation [4,0,1,2,3,5] to the before state, moving the element at index 4 to the front, shifting the first three elements right, and keeping the last element unchanged.

## Q08-009

When the action is K3, the next state is a left rotation of the current state by one position, resulting in the permutation [5,0,1,2,3,4]. This rule applies regardless of the positions of the blue cards, as all observed transitions for K3 exhibit this consistent permutation.
