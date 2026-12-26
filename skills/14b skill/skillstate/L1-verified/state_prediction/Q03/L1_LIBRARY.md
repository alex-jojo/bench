# L1 Skill Library

## Q03-001

When action K3 is performed and both blue cards are in the left half (positions 1-3), the cards at positions 3 and 5 are swapped, resulting in the permutation [0,1,4,3,2,5]. This rule applies consistently across all observed transitions where the condition of both blue cards being in the left half is met.

## Q03-002

When the action is K1 and the two green cards are in the right half (positions 4,5,6), the permutation [0,2,3,4,5,1] swaps the first green card (position 3) with the second (position 6) while preserving other cards' order within halves. Counterexamples show this rule fails when green cards are in positions 3,4 (not both in 4,5,6). The correct condition requires both green cards to be in the right half (positions 4,5,6), not just 3,4,5, and the permutation swaps their positions as described.

## Q03-003

When the two blue cards are in the right half (positions 4-6), the action K3 swaps the cards at positions 2 and 4, leaving the rest unchanged. This condition is confirmed by in_bucket examples where blue cards are in positions 4-6 and the next_state reflects a swap of positions 2 and 4. Counterexamples where blue cards are not both in positions 4-6 or where other positions change violate the rule, confirming the revised condition and action.

## Q03-004

When the two red cards are in positions 4-6 (BOTH_RIGHT), pressing K2 applies the permutation [0,5,2,3,4,1], swapping the first and sixth cards while keeping positions 3, 4, and 5 unchanged. The in_bucket examples confirm this rule, as each instance with red cards in 4-6 produced the expected permutation. The cross_feedback counterexample does not contradict the rule because it involves red cards in positions 1 and 6 (SPLIT), which falls outside the rule's condition. The rule remains valid as it specifies a scenario where the permutation is applied, not an exclusive condition.

## Q03-005

When the action is K3 and the two blue cards are split (one in positions 1-3, one in 4-6), the next state is the current queue shifted left by one, with the first card moved to the end. This applies to all observed transitions where blue cards are split, producing the permutation [1,2,3,4,5,0] (zero-based input indices for each output position).

## Q03-006

When action K2 is performed and the two red (R) cards are split (one in the first half and one in the second half of the queue), the next state is determined by applying the permutation [2,0,1,3,4,5], which swaps the first three positions as [position 2, position 0, position 1] while leaving the last three positions unchanged.

## Q03-007

When the two green cards are split (one in the first three positions and one in the last three positions), pressing K1 reverses the first three positions of the queue while leaving the last three unchanged. This is determined by observing that in all provided transitions, the effect of K1 corresponds to reversing the first three elements of the queue whenever the inspected color (green) has one card in the first half and one in the second half, with no examples showing different behavior for other configurations.

## Q03-008

When the action is K1 and both green cards are in the left half (positions 0-2), the next state is formed by taking the card at position 4 (original fifth element), placing it at position 0, then moving the original positions 0 and 1 to positions 1 and 2, with the rest of the positions (3, 4, 5) filled by original positions 2, 3, and 5 respectively, resulting in the permutation [4,0,1,2,3,5].

## Q03-009

When K2 is pressed and both red cards are in the left half (positions 0-2 in the before state), the next state is formed by moving the last element of the queue to the front, followed by the remaining elements in their original order. This permutation [5,0,1,2,3,4] applies exclusively when the two red cards are in the first three positions (BOTH_LEFT), as observed in all transitions where this condition holds.
