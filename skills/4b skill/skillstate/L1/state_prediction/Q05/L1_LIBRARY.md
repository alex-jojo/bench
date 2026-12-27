# L1 Skill Library

## Q05-001

When both blue cards are in the left half (positions 0-2), swap the cards at positions 2 and 4 to form the next state.

## Q05-002

When the action is K3, the permutation swaps the cards at positions 1 and 5, regardless of the color. The color 'G' (green) is the inspected color for K3, but the action's effect is determined by the fixed permutation [0,2,3,4,5,1], which always swaps the cards in positions 1 and 5.

## Q05-003

When the action is K2, swap the cards at positions 1 and 3 in the queue regardless of the red cards' positions. This rule applies to all transitions, as the permutation consistently swaps indices 1 and 3 across all before states.

## Q05-004

When the action is K2 (red) and the two red cards are split (one in the first half and one in the second half), the next state is formed by swapping the elements at positions 1 and 4 in the queue.

## Q05-005

When K1 is pressed and the two blue cards are split (one in each half), the queue is rotated left by one position, moving the last card to the front.

## Q05-006

When both blue cards are in the second half of the queue (positions 4-6), the first blue card is moved to the first position, and the second blue card remains in its original position. This is determined by checking if both blue cards are in the second half (0-based indices 3-5) before the action. The next state is computed by swapping the first blue card with the first position and leaving the second blue card unchanged.

## Q05-007

When K3 is pressed, the card at position 3 is moved to position 0 and the card at position 0 is moved to position 3. This action is triggered regardless of the color distribution, as the permutation [3,1,2,0,4,5] consistently swaps positions 0 and 3 across all observed transitions.

## Q05-008

When the action is K3 (green), the queue is rearranged by moving the card at position 4 to the front (index 0), the card at position 0 to index 1, and shifting the remaining cards in order (positions 2-5 remain as original indices 1-3 and 5). This results in a permutation [4,0,1,2,3,5], which is consistently applied across all observed transitions for K3.

## Q05-009

When the action is K2, the next state is formed by moving the last card to the front and shifting the rest to the right, resulting in a permutation [5,0,1,2,3,4].
