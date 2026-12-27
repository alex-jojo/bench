# L1 Skill Library

## Q02-001

When the action is K3, the queue is permuted by swapping the cards at positions 3 and 5 (zero-based), regardless of the color of the cards. This results in the next_state being [0,1,2,4,5,3] for all cases, which corresponds to the observed effect.

## Q02-002

When the key is K1, the action applies the permutation [0,1,3,4,5,2], which moves the two blue cards to positions 2 and 3 and swaps the cards at positions 2 and 5.

## Q02-003

When K2 is pressed, the third and sixth positions in the queue are swapped. This action is triggered regardless of the positions of the green cards, as the rearrangement rule for K2 is consistently to swap positions 2 and 5 (third and sixth in zero-based index) in all observed cases.

## Q02-004

For action K2, if the two green cards are both in the left half (positions 1-3), swap their positions and move the first one to the end. If they are split (one in each half), move the left green card to the end.

## Q02-005

When both blue cards are in the first half (positions 0-2), swap the cards at positions 1 and 4 to form the next state.

## Q02-006

When the action is K3, the first three elements of the queue are rotated left by two positions. This is determined by the inspection color 'R' (red) associated with K3, and the rule applies universally to the first three cards regardless of their colors, as the observed effect consistently permutes the first three elements as [2,0,1] in all transitions.

## Q02-007

When K1 is pressed and the blue cards are split (one in each half), the left blue card is moved to the right half, and the right blue card is moved to the left half. The permutation is determined by rotating the first three cards to the end, maintaining the relative order of the remaining cards.

## Q02-008

When K3 is pressed, the cards at positions 0 and 3 are swapped, regardless of the red cards' positions. This action results in a permutation where the card originally at position 0 moves to 3, and the card at position 3 moves to 0, while other cards remain unchanged. The observed effect consistently applies this swap across all transitions, indicating a fixed permutation rule for K3's action.

## Q02-009

When K2 is pressed, the permutation [4,0,1,2,3,5] is applied to the queue, moving the green card at original position 4 to the front and the green card at original position 0 to the second position, while maintaining the rest of the order. This rule applies regardless of the initial positions of the green cards.
