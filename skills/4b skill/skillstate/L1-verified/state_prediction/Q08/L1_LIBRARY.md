# L1 Skill Library

## Q08-001

When both green cards are in the left half (positions 0-2), K1 moves the second green card to position 5. The first green remains in its original position. This applies only when both greens are in the left half and the second green is not already in position 5. The rule is validated by in_bucket examples where both greens are in the left half and the second green is moved to the end. Counterexamples in cross_feedback indicate the rule is not triggered when greens are not both in the left half, aligning with the condition. The update is to swap the second green to position 5, preserving the first green's position. Other cases remain unobserved and unverified.

## Q08-002

When the action is K2, swap the third and fifth elements in the queue regardless of the color or position of the red cards. However, if the third and fifth elements are of the same color, they are not swapped. This rule aligns with the in_bucket examples and resolves the counterexamples by considering color consistency between the third and fifth positions. The color associated with K2 (red) is used to determine whether a swap occurs based on color matching between the third and fifth elements. If they are the same color, no swap; if different, swap them. This condition differentiates the positive and counterexample groups, ensuring the rule applies consistently across all cases.

## Q08-003

The action K2 swaps the second and sixth positions in the queue regardless of the color arrangement. This is determined by the consistent permutation [0,2,3,4,5,1], which always swaps indices 1 and 5 (second and sixth positions) across all transitions. The rule applies universally for K2, as the permutation remains unchanged regardless of the positions of the R cards, indicating a fixed rearrangement rule for this key.

## Q08-004

When both blue cards are in the left half (positions 1-3), K3 swaps the cards at positions 1 and 5, resulting in the permutation [0,5,2,3,4,1].

## Q08-005

When the action is K3, if the two blue cards are in the first three positions (BOTH_LEFT) or split, the first three elements are rotated left by one. If they are in the last three (BOTH_RIGHT), the last three elements are rotated left by one.

## Q08-006

When the two red cards are both in the first half (positions 1-3), the action K2 swaps the fourth element with the first element and shifts the first three elements right, resulting in a permutation where the fourth element becomes the first, followed by the first three elements shifted right.

## Q08-007

When the action is K1, the permutation swaps positions 0 and 3 of the before state, regardless of the green cards' positions. This is determined by the consistent application of the permutation [3,1,2,0,4,5] across all transitions, which swaps the first and fourth elements while leaving others unchanged.

## Q08-008

When the action is K1, the card at index 4 is moved to the front, followed by the remaining cards in their original order. This applies regardless of the color distribution, as the permutation [4,0,1,2,3,5] consistently reorders the queue by shifting the card at position 4 to the first position.

## Q08-009

The action K3 rotates the queue left by one position, moving the last element to the front. This occurs when both blue cards are in the right half (positions 4-6), triggering a rotation where the last card moves to the front, and all others shift right. If blue cards are split or in the left half, the same rotation applies, indicating the rule is universally triggered by the color 'B' inspection, not positional split.
