# L1 Skill Library

## Q11-001

When the action is K1 and both red cards are in the left half (positions 1-3), the next state is obtained by rotating the last three elements left once, resulting in the permutation [0,1,2,4,5,3].

## Q11-002

When the two green cards are split (one in the left half and one in the right half), the action K2 swaps the cards at positions 3 and 5 (0-based indices).

## Q11-003

When the action is K3 and both blue cards are in the right half (positions 3-5), apply the permutation [0,1,5,3,4,2] to rearrange the queue.

## Q11-004

When the action is K3, the next_state is derived by applying the permutation [0,2,3,4,5,1] to the before state, moving the element at position 1 to the end and shifting others left.

## Q11-005

When the action is K1, the next_state is obtained by swapping the cards at positions 1 and 4 in the before state.

## Q11-006

When the action is K2, the next state is obtained by moving the last card in the before state to the front. This is determined by the permutation [1,2,3,4,5,0], which shifts the last element to position 0 while preserving the order of the first five elements. The condition is solely the action being K2, as all observed transitions follow this consistent rearrangement regardless of card colors or positions.

## Q11-007

When the red cards are split (one in the first three positions and one in the last three), the action K1 rearranges the first three elements of the queue by rotating them left by two positions, resulting in the permutation [2,0,1,3,4,5].

## Q11-008

When the action is K3 and both blue cards are in the first three positions (BOTH_LEFT), the next state is obtained by swapping the elements at positions 0 and 3, leaving other positions unchanged.

## Q11-009

When the action is K2 and both green cards are in the left half (positions 0-2), the next_state is a permutation where the last element (index 5) moves to the front, and the rest shift right. This rule applies consistently across all observed transitions where the green cards are positioned in the left half, resulting in the same rotation effect.
