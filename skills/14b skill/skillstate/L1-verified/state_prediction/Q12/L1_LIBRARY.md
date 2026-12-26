# L1 Skill Library

## Q12-001

When K3 is pressed and the two red cards are split (one in positions 1-3 and the other in 4-6), apply the permutation [0,1,2,4,5,3], swapping the third and fifth positions while moving the fourth position's card to the third and the fifth to the sixth. This rearrangement consistently applies to all observed transitions under the SPLIT condition for K3, which inspects red cards.

## Q12-002

When the two blue cards are in the back half (positions 4-6), pressing K1 applies the permutation [0,1,3,4,5,2], which swaps the third and sixth positions and rotates the fourth, fifth, and sixth positions forward, leaving the first two unchanged.

## Q12-003

When pressing K2 (green), if the two green cards are split (one in the first half [positions 0-2] and one in the second half [positions 3-5]), the permutation [0,1,5,3,4,2] swaps positions 2 and 5. This rule applies consistently to all observed transitions where the green cards are split, moving the second half green card to position 2 and the first half green card to position 5 while leaving other positions unchanged.

## Q12-004

When pressing K1 (which inspects blue), if both blue cards are in the left half (positions 0-2), swap the cards at positions 1 and 3 (zero-based) while leaving the rest unchanged. This rule applies to the observed transitions where the permutation [0,3,2,1,4,5] results from swapping the second and fourth elements when both blue cards are in the first three positions.

## Q12-005

When the action is K2 and the two green cards are in the left half (positions 1-3 in one-based, 0-2 in zero-based), the queue is rotated left by one, moving the first element to the end (permutation [1,2,3,4,5,0]). This rule applies consistently across all observed transitions where the green cards are in the left half, as the same rearrangement is applied regardless of card identities.

## Q12-006

When the action is K3 and both red cards are in the first half (positions 1-3), the permutation [2,0,1,3,4,5] is applied, moving the third element to the front and reordering the first two. This rule consistently transforms the queue in all recorded instances where both red cards occupy positions 1-3. Counterexamples involve unmet conditions (e.g., split or second-half reds), where the rule does not apply, leaving those cases unobserved or uncertain. The rule remains valid for the supported cases, with no contradictions in the consistent examples.

## Q12-007

When the two green cards are in the right half (positions 4-6), pressing K2 swaps the first card of the right half (position 3) to the front, followed by the original first three cards, then leaves the rest unchanged, resulting in the permutation [3,0,1,2,4,5].

## Q12-008

When action K1 is performed, if the two blue cards are in a SPLIT configuration (one in positions 1-3 and one in positions 4-6), the queue is rearranged by moving the fifth element (original position 5) to the front, followed by the first, second, third, and fourth elements in order, with the sixth element remaining at the end. This rule applies consistently across all observed transitions where the blue cards are split, producing the permutation [4,0,1,2,3,5] (zero-based indices). The counterexample in cross_feedback is invalid because the blue cards were both in positions 4-6 (BOTH_RIGHT), not SPLIT, meaning the rule did not apply, and thus the observed outcome does not contradict the skill.

## Q12-009

When the two R cards are in the right half (positions 4-6), pressing K3 swaps the first and last cards of the queue, resulting in the permutation [5,1,2,3,4,0], where the last card (index 5) moves to the front (index 0) and the first card (index 0) moves to the end (index 5), while the middle cards remain unchanged.
