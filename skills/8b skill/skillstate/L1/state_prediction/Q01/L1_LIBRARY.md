# L1 Skill Library

## Q01-001

When the action is K3, the rightmost green card is swapped with the last card in the queue. This rule applies when both green cards are in the right half (positions 4-5), split (one in each half), or both in the left half (positions 0-2), as the rightmost green card is always moved to the end by swapping with the last card. The condition is that the action is K3, and the next state is the queue after this swap.

## Q01-002

When the action is K3 and the two green cards are both in positions 4-6 (indices 3-5), swap them.

## Q01-003

When K1 is pressed, if both red cards are in the right half (positions 3-5), swap them by exchanging the cards at positions 3 and 4. This rule applies when the two red cards are both in the right half, and the action swaps their positions to achieve the observed permutation.

## Q01-004

When K3 is pressed, the last three elements of the queue are rotated left once. The condition is that the action is K3, and the next state is computed by rotating the last three elements left once, resulting in the permutation [0,1,2,3,4,5] transformed to [0,1,2,4,5,3].

## Q01-005

When the action is K3 and both green cards are in the right half (positions 4-6), swap their positions. Otherwise, leave the queue unchanged.

## Q01-006

When the two blue cards are in positions 2 and 3 (third and fourth), applying K2 swaps them. Otherwise, the rule is left open.

## Q01-007

When K2 is pressed, swap the cards at positions 2 and 5. This action consistently swaps the elements at indices 2 and 5 in the queue, regardless of their colors, as evidenced by the uniform permutation [0,1,3,4,5,2] across all transitions. The inspection color B for K2 indicates the action targets blue cards, but the specific positions swapped are always 2 and 5, aligning with the observed effect.

## Q01-008

When the two blue cards are in positions 2 and 4, applying K2 swaps them at those indices.

## Q01-009

When the action is K2, if the two B cards are in positions 2 and 5, swap them. Otherwise, leave the state unchanged.

## Q01-010

When using K1, if both red cards are in the first three positions (BOTH_LEFT), swap them. The permutation swaps positions 1 and 2, leaving other cards unchanged.

## Q01-011

When the action is K2 and both blue cards are in the left half (positions 0-2), apply the permutation [0,2,3,4,5,1] to rearrange the queue.

## Q01-012

When the action is K2 and the two blue cards are in split positions (one in the first half and one in the second half of the queue), swap their positions. Otherwise, leave the queue unchanged.

## Q01-013

When the action is K2, if the two blue cards are in positions 1 and 4, swap them. Otherwise, leave the state unchanged.

## Q01-014

When the action is K2 and the two blue cards are in positions 1 and 5, swap them.

## Q01-015

When both Red cards are in the first two positions (indices 0 and 1), the action K1 swaps them. Otherwise, the rule is unspecified.

## Q01-016

When action K3 is performed and both G cards are in the first three positions (BOTH_LEFT), move the first card to the end of the queue. This results in a left rotation of the entire queue by one position, shifting all elements left and placing the first element at the end.

## Q01-017

When the action is K1 and both red cards are in the first three positions (BOTH_LEFT), the next state is obtained by reversing the first three elements of the queue, resulting in the permutation [2,1,0,3,4,5].

## Q01-018

When the two red cards are in split positions (one in the left half and one in the right half), the action K1 swaps the first and fourth elements of the queue, moving the right red card to the front and the left red card to the second position. Otherwise, the action has no effect.

## Q01-019

When the action is K2 and the card at position 3 is blue, the next state is formed by moving the card at index 3 to position 0, shifting the first three cards right while keeping the rest unchanged.

## Q01-020

When action K1 is performed and the inspected color (red) is split (one card in positions 1-3, one in 4-6), move the right card to the front, displacing the original first card to position 1 and shifting others right. This results in the permutation [4,0,1,2,3,5].

## Q01-021

When the inspected color (blue) is in a split state (one card in the first three positions and one in the last three positions), the action K2 swaps the two blue cards. This rule applies specifically to the case where both blue cards are positioned such that one is in the first half (positions 0-2) and the other in the second half (positions 3-5), and the action K2 rearranges them by exchanging their positions.

## Q01-022

For the action K1, if the two red cards are in split positions (one in the left half and one in the right half), swap the first and last elements of the queue.

## Q01-023

When the two blue cards are split (one in the first three positions and one in the last three positions), the action K2 swaps the first and last cards in the queue.
