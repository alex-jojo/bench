# L1 Skill Library

## Q06-001

For action K3, the next state is computed by cycling the elements at positions 3, 4, and 5: the element at position 3 moves to 5, position 4 moves to 3, and position 5 moves to 4.

## Q06-002

When the two green cards are split (one in the left half and one in the right half), the action swaps the cards at positions 3 and 5 in the queue.

## Q06-003

When both green cards are in the first three positions, the second green moves to the end, and the first green moves to the position of the second green.

## Q06-004

When K2 is pressed, the queue is rearranged by swapping the cards at positions 1 and 5 (zero-based), while maintaining the order of the other cards. This results in the permutation [0,5,2,3,4,1], which is applied regardless of the specific cards in the queue.

## Q06-005

When K2 is pressed, the queue is rotated left by one position. This is determined by the consistent permutation [1,2,3,4,5,0] across all transitions, which shifts each card to the next position in the queue, with the first card moving to the end. The color 'B' (blue) is associated with K2, but the action's effect is a universal left rotation, not dependent on the positions of blue cards.

## Q06-006

When the action is K1, the first three positions are rotated left by one, resulting in the permutation [2,0,1,3,4,5]. This rule applies regardless of the positions of green cards, as the observed effect consistently swaps the first three elements in the queue.

## Q06-007

When both blue cards are in the first half (positions 0-2), the first four elements are rotated left by one, resulting in the permutation [3,0,1,2,4,5].

## Q06-008

When both red cards are in the first half (positions 0-2), K3 swaps the card at position 0 with the card at position 4, leaving other positions unchanged.

## Q06-009

When K3 is pressed, the last card in the queue is moved to the front, and all other cards are shifted right by one position. This results in a permutation where the last element becomes the first, and the rest follow in order.
