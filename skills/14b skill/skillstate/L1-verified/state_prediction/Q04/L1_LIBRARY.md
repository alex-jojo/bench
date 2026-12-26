# L1 Skill Library

## Q04-001

When K1 is pressed and both red cards are in the first three positions (BOTH_LEFT), the last three elements of the queue are rotated left by one. This results in a permutation where positions 4, 5, and 6 are updated to the original positions 5, 6, and 4 respectively, leaving the first three positions unchanged. The counterexamples in cross_feedback do not contradict this rule because they involve scenarios where red cards are not in the first three positions, thus the rule's condition is not met, and the observed changes are unrelated to the stated rule.

## Q04-002

When K3 is pressed and the two blue cards are split (one in positions 0-2 and the other in 3-5), swap the cards at positions 3 and 5 (zero-based) in the queue.

## Q04-003

When pressing K1, if the two red cards are split between the left and right halves of the queue, the right red card is moved to the end of the left half (position 3), and the card originally in position 3 is moved to the end of the right half (position 6). This rule applies consistently to all observed transitions where the red cards are split, resulting in the specified permutation of the queue.

## Q04-004

When the action is K2 and the two green cards are split (one in the first three positions and one in the last three positions), the next state is formed by rotating the cards in positions 2, 3, 4, and 5 clockwise, with the card at position 2 moving to position 5, position 3 to 2, position 4 to 3, and position 5 to 4. This rearrangement applies consistently across all observed transitions where the green cards are split, as verified by the permutation [0,1,3,4,5,2] which reflects this rotation.

## Q04-005

When pressing K3 (which inspects blue cards), the permutation [0,2,3,4,5,1] is applied exclusively when both blue cards are in the right half (positions 4-6). This is supported by seven consistent cases in `in_bucket` where the condition matched and the expected outcome aligned with the rule. Counterexamples in `cross_feedback` show the permutation applied when blue cards were split or in the left half, violating the condition. These discrepancies suggest either data inconsistencies or unobserved factors, but the rule remains valid for cases meeting the specified condition. Unobserved cases where blue cards are not in the right half are left open, as the rule does not claim to govern them.

## Q04-006

When action is K2 and both inspected green cards are in the first three positions (BOTH_LEFT), swap the cards at positions 1 and 3 (zero-based indices 1 and 3) to form the next state.

## Q04-007

When action K3 is pressed, if both inspected B cards are in the left half (positions 0-2), the queue's first three elements are permuted as [2,0,1] while the last three remain unchanged. This rule applies only when both B cards are in the left half, and the permutation is determined by the fixed rearrangement [2,0,1,3,4,5]. The counterexamples involve cases where the condition is unmet, and the rule does not specify behavior for those scenarios, leaving them open.

## Q04-008

When K2 is pressed and both green cards are in the right half (positions 4-6), the permutation [5,0,1,2,3,4] is applied, moving the last card to the front. This rule applies consistently across all observed transitions where the green cards are located in the right half, regardless of the color of the card being moved. The counterexample in cross_feedback does not violate the rule because it fails the condition (one green card is in the left half), rendering the rule inapplicable. The uncertain case involves unmet conditions and thus does not test the rule's scope.

## Q04-009

When the action is K1 and both red cards are in the second half (positions 4-6), the permutation swaps the first and last elements of the queue, resulting in the next state [5,1,2,3,4,0].
