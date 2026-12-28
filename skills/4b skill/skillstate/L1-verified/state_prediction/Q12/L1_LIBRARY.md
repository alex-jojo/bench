# L1 Skill Library

## Q12-001

When K3 is pressed, if the right half (positions 4-6) contains at least one red card, rotate the right half left by one position (positions 4→3, 5→4, 6→5, with position 3’s card moving to 6). Otherwise, no change occurs. The rule applies exclusively to the right half; left half remains unchanged. The condition is strictly the presence of red cards in the right half, with no exceptions or hidden causes. Counterexamples are resolved by ensuring the rule’s scope is confined to the right half when the condition is met, and no changes occur when it is not.

## Q12-002

When the action is K1, the next_state is obtained by applying the permutation [0,1,3,4,5,2], which rotates the cards in positions 2-5 left by one. This rule applies regardless of the positions of the blue cards (B), as the same permutation is used for all cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for K1.

## Q12-003

When the action is K2, the next state is determined by permuting the queue positions [0,1,5,3,4,2], swapping the cards at positions 2 and 5 while keeping others unchanged.

## Q12-004

When K1 is pressed, the two blue cards are swapped in the queue. This action is triggered regardless of their positions, as the permutation [0,3,2,1,4,5] consistently swaps the two blue cards across all observed transitions. The rule applies to the two blue cards, not fixed positions, and is validated by the consistent behavior in in_bucket and cross_feedback examples, despite initial contradictions due to misinterpretation of the blue card locations in some cases. The condition is that the two blue cards are identified, and their positions are swapped in the queue. The exact update is to swap the two blue cards in the queue, preserving other values. Other cases remain open due to incomplete data.

## Q12-005

When the action is K2, the queue is rotated left by one position, moving the first element to the end. This results in a permutation where each card's new position is the previous position minus one (with the first card moving to the sixth position).

## Q12-006

When both red cards are in the first half (BOTH_LEFT), apply the permutation [2,0,1,3,4,5] to the queue, swapping the first two red cards with the third position and reversing their order.

## Q12-007

When action K2 is performed, the card at index 3 (fourth position) is moved to the front, followed by the remaining cards in their original order (indices 0, 1, 2, 4, 5). This rearrangement applies consistently regardless of color, as the permutation [3,0,1,2,4,5] is derived from the observed transitions.

## Q12-008

When the two blue cards are in the left half or split, the action K1 moves the card from position 4 to the front, followed by shifting the remaining cards right by one position, with the last card remaining unchanged.

## Q12-009

When K3 is pressed, the first and last elements of the queue are swapped, while the middle elements remain in their original order.
