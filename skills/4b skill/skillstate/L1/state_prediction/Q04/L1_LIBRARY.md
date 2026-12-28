# L1 Skill Library

## Q04-001

When the action is K1, the effect is to swap the fourth and sixth elements (indices 3 and 5) in the queue, regardless of the positions of the red cards, as the permutation [0,1,2,4,5,3] consistently repositions these elements across all observed transitions.

## Q04-002

When K3 is pressed, if the two blue cards are split (one in positions 1-3 and one in 4-6), the action swaps the cards in positions 3 and 5. This is determined by checking the before state for blue cards' positions, and applying the permutation [0,1,2,5,4,3] to generate the next_state.

## Q04-003

When the two red cards are split (one in the left half, one in the right), the right red card is moved to the left half, and the left red card is moved to the right half. The exact positions are determined by the current positions of the red cards.

## Q04-004

When K2 is pressed, if the two green cards are in SPLIT (one in positions 1-3 and one in 4-6), swap the third and sixth positions in the queue.

## Q04-005

When K3 is pressed, the two blue cards are moved to positions 2 and 3 if both are in the right half (positions 4-6), or to positions 2 and 4 if split (one in each half). The rest of the cards follow the permutation [0,2,3,4,5,1].

## Q04-006

When the action is K2, the cards at positions 1 and 3 are swapped. The condition is that the action is K2, and the next state is computed by swapping the cards in positions 1 and 3 regardless of the green cards' positions.

## Q04-007

When both blue cards are in the left half (positions 0-2), the first three elements are rotated right by one.

## Q04-008

When action K2 is performed, the queue is rotated such that the last element (index 5) moves to the front, and all other elements shift right by one position. This results in a permutation [5,0,1,2,3,4], which is a consistent rotation rule for K2 regardless of the state's color distribution or card positions.

## Q04-009

When K1 is pressed, the queue is rotated such that the last card moves to the front and the first card moves to the end, resulting in a permutation [5,1,2,3,4,0].
