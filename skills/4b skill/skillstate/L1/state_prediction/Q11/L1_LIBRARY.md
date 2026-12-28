# L1 Skill Library

## Q11-001

When K1 is pressed, if the two red cards are in the first half (BOTH_LEFT), the action swaps the cards at positions 3 and 5 in the before state. This is determined by checking the positions of the two red cards before the action. If they are both in positions 1–3, the next state is formed by swapping the cards originally at indices 3 and 5. Other cases are not specified.

## Q11-002

When the action is K2, swap the cards at positions 3 and 5 in the queue. This applies when both green cards are in the right half (positions 4-6), or when one is in the right half and the other is in the left. The rearrangement always swaps the cards at indices 3 and 5, regardless of the green cards' specific positions, as the effect is consistently a permutation of [0,1,2,5,4,3].

## Q11-003

When the action is K3, swap the cards at positions 2 and 5 in the queue.

## Q11-004

When K3 is pressed, the permutation [0,2,3,4,5,1] is applied, swapping the card at position 1 with position 5 and moving the card at position 2 to position 1. This rearrangement occurs regardless of the positions of the blue cards, as the action's effect is determined by the fixed permutation, not the color's distribution. The color is used to identify the target cards, but the permutation remains consistent across all cases.

## Q11-005

For action K1, if the two red cards are in the same half (both left or both right), the left red card moves to position 1, and the right one remains in its original position. If the red cards are split (one in each half), no change occurs. The permutation [0,4,2,3,1,5] swaps positions 1 and 4 when the red cards are in the right half, but leaves them unchanged when split.

## Q11-006

When action K2 is performed, the queue is permuted as [1,2,3,4,5,0], moving the last card to the front and shifting all others right by one position. This rule applies regardless of the initial state, as the permutation consistently rearranges the queue in this manner across all observed transitions.

## Q11-007

When the action is K1, the first three elements of the queue are rotated left by one position if both red cards are in the first three positions (BOTH_LEFT). The next state is computed by moving the card at position 2 to position 0, the card at position 0 to position 1, and the card at position 1 to position 2, while the remaining elements remain unchanged.

## Q11-008

When K3 is pressed (blue color), the queue is permuted as [3,1,2,0,4,5], swapping the card at position 0 with position 3 and moving the blue cards to positions 1 and 3.

## Q11-009

When both green cards are in the left half (positions 1-3), K2 moves the last card to the front, shifting the rest right. The next state is a permutation where the last element becomes the first, followed by the original first five elements in order.
