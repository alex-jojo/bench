# L1 Skill Library

## Q02-001

When the action is K3, the queue is permuted by swapping the cards at positions 3 and 5 (zero-based), regardless of the color of the cards. This results in the next_state being [0,1,2,4,5,3] for all cases, which corresponds to the observed effect.

## Q02-002

When the key is K1, the action applies the permutation [0,1,3,4,5,2], which moves the two blue cards to positions 2 and 3 and swaps the cards at positions 2 and 5.

## Q02-003

When K2 is pressed, the third and sixth positions in the queue are swapped. This action is triggered regardless of the positions of the green cards, as the rearrangement rule for K2 is consistently to swap positions 2 and 5 (third and sixth in 1-based indexing) in all observed cases. The correct condition is that K2 swaps positions 2 and 5 (zero-based) in the queue, ensuring consistency across all examples. The update is to swap the elements at indices 2 and 5 (third and sixth in 1-based) in the queue, preserving unaffected values and adhering to the public task guide. Other cases remain unobserved and open.

## Q02-004

For action K2, if the two green cards are both in the left half (positions 1-3), swap their positions and move the first one to the end. If they are split (one in each half), move the left green card to the end. If both are in the right half (positions 4-6), no action is taken. The rule applies only to green cards, leaving other cards unchanged. The condition on 'before' is based on the positions of the two green cards relative to the queue's halves. The update ensures the left green is moved to the end in split cases, and swaps/shifts in left-half cases, while ignoring right-half scenarios. Other cases remain unobserved due to insufficient evidence.

## Q02-005

When both blue cards are in the first half (positions 0-2), swap the cards at positions 1 and 4 to form the next state.

## Q02-006

When the action is K3, the first three elements of the queue are rotated left by two positions if the color of the first three elements matches the inspection color 'R'. This is determined by the inspection color 'R' associated with K3, and the rule applies only when the first three elements contain the inspection color. The rule is validated by in_bucket examples where the first three elements match the inspection color, but contradicted in cross_feedback cases where the first three elements do not match the inspection color, indicating the condition is dependent on the color of the first three elements.

## Q02-007

When K1 is pressed and the blue cards are split (one in each half), the left blue card is moved to the right half, and the right blue card is moved to the left half. The permutation is determined by rotating the first three cards to the end, maintaining the relative order of the remaining cards.

## Q02-008

When K3 is pressed, the cards at positions 0 and 3 are swapped, regardless of the red cards' positions. This action results in a permutation where the card originally at position 0 moves to 3, and the card at position 3 moves to 0, while other cards remain unchanged. The observed effect consistently applies this swap across all transitions, indicating a fixed permutation rule for K3's action.

## Q02-009

When K2 is pressed, the permutation [4,0,1,2,3,5] is applied to the queue, moving the green card at original position 4 to the front and the green card at original position 0 to the second position, while maintaining the rest of the order. This rule applies regardless of the initial positions of the green cards.
