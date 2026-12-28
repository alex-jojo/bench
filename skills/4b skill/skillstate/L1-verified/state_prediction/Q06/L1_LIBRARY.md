# L1 Skill Library

## Q06-001

For action K3, the next state is computed by cycling the elements at positions 3, 4, and 5: the element at position 3 moves to 5, position 4 moves to 3, and position 5 moves to 4.

## Q06-002

When the two green cards are split (one in the left half and one in the right half), the action swaps the cards at positions 3 and 5 in the queue.

## Q06-003

When both green cards are in the first three positions (BOTH_LEFT), the second green moves to the end, and the first green moves to the position of the second green. The rule applies only when both greens are in the first three positions; otherwise, the action is invalid. Counterexamples arise when the condition is not met, but the rule is incorrectly applied. The correct condition ensures the rule is triggered only for BOTH_LEFT cases, aligning with in_bucket examples and rejecting cross_feedback violations. The update preserves unaffected values and adheres to the public task guide.

## Q06-004

When K2 is pressed, the queue is rearranged by swapping the cards at positions 1 and 5 (zero-based), while maintaining the order of the other cards. This results in the permutation [0,5,2,3,4,1], which is applied regardless of the specific cards in the queue.

## Q06-005

When K2 is pressed, the queue is rotated left if the leftmost blue card is in the left half (positions 1–3), rotated right if the rightmost blue card is in the right half (positions 4–6), and remains unchanged if split. This rule aligns with in_bucket examples (e.g., blue cards in left/right halves triggering rotations) but contradicts cross_feedback counterexamples (e.g., rightmost blue in right half but no rotation). The condition remains uncertain due to conflicting evidence, as some cases violate the rule's predictions. The rule’s validity hinges on consistent blue card positioning, but exceptions suggest the condition is not fully defined. The update is applied based on the position of the leftmost or rightmost blue card, not both cards’ positions. The rule is tentatively accepted but requires further validation.

## Q06-006

When the action is K1, the first three positions are rotated left by one, resulting in the permutation [2,0,1,3,4,5]. This rule applies regardless of the positions of green cards, as the observed effect consistently swaps the first three elements in the queue.

## Q06-007

When both blue cards are in the first half (positions 0-2), the first four elements are rotated left by one, resulting in the permutation [3,0,1,2,4,5].

## Q06-008

When both red cards are in the first half (positions 0-2), K3 swaps the card at position 0 with the card at position 4, leaving other positions unchanged.

## Q06-009

When K3 is pressed, the last card in the queue is moved to the front, and all other cards are shifted right by one position. This results in a permutation where the last element becomes the first, and the rest follow in order.
