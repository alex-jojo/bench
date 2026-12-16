# L1 Skill Library

## Q04-001

When the action is K1 and both red cards are in the left half (positions 0-2), the next state is obtained by rotating the last three elements left once, resulting in the permutation [0,1,2,4,5,3].

## Q04-002

When the two blue cards are split (one in the left half and one in the right half), the action K3 swaps positions 3 and 5. Otherwise, no change.

## Q04-003

When the action is K1 and the two red cards are split (one in the first three positions and one in the last three), the next state is formed by swapping the elements at original positions 2 and 5, and rotating the elements at positions 3, 4, and 5 to the left. This results in the permutation [0,1,3,4,5,2].

## Q04-004

When the action is K2, the next_state is formed by swapping the elements at positions 2 and 5 in the before state. This rule applies regardless of the card colors, as all observed transitions consistently show this permutation. The inspection color for K2 (green) does not directly influence the permutation, but the action is associated with the color as per the task setup.

## Q04-005

When the action is K3, the next_state is computed by applying the permutation [0,2,3,4,5,1] to the before state, moving the second card to position 1, the third to position 2, the fourth to position 3, the fifth to position 4, and the sixth to position 5, while leaving the first card unchanged. This rule applies unconditionally for K3, as all observed transitions exhibit this exact permutation regardless of the initial configuration of B cards.

## Q04-006

When the action is K2 and both green cards are in the left half (positions 0-2), swap positions 1 and 3. Otherwise, leave the state unchanged.

## Q04-007

When the action is K3 and both Blue cards are in the left half (positions 0-2), the next state is the permutation [2,0,1,3,4,5]. Otherwise, the rule is not specified.

## Q04-008

When the action is K2 and both green cards are in the right half (positions 3-5), the next state is obtained by moving the last element to the front and shifting the rest right, applying the permutation [5,0,1,2,3,4].

## Q04-009

When the action is K1 and both red cards are in the second half (BOTH_RIGHT), the next state is obtained by swapping the first and last elements of the queue, leaving the middle four elements unchanged. This permutation is [5,1,2,3,4,0].
