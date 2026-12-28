# L1 Skill Library

## Q11-001

When K1 is pressed, if the two red cards are in the first half (BOTH_LEFT), the action swaps the cards at positions 3 and 5 in the before state. This rule is validated by in_bucket examples where red cards are both in positions 1–3, and the next_state reflects this swap. Cross_feedback counterexamples show that when red cards are split (SPLIT) or in the second half (BOTH_RIGHT), the action differs, but these cases are not covered by the rule. The rule remains specific to BOTH_LEFT, as other scenarios are unobserved and not constrained by the evidence.

## Q11-002

When the action is K2, swap the green cards if they are in the right half (positions 4-6) or split (one in each half). The rearrangement ensures green cards are in the right half or split after the action, regardless of their initial positions. This applies only when the green cards are in the right half or split; otherwise, no swap occurs. The update swaps green cards' positions within the right half or between halves to meet the condition, preserving unaffected cards' order. Other cases remain unobserved and unverified.

## Q11-003

When the action is K3, swap the two B cards if they are in different halves (one in positions 1–3, one in 4–6). Otherwise, do nothing. The update swaps the B cards' positions if they span halves, preserving other values. This rule aligns with in_bucket examples and resolves cross_feedback contradictions by focusing on B card positions rather than fixed positions 2 and 5.

## Q11-004

When K3 is pressed, the permutation [0,2,3,4,5,1] is applied, swapping the card at position 1 with position 5 and moving the card at position 2 to position 1. This rearrangement occurs regardless of the positions of the blue cards, as the action's effect is determined by the fixed permutation, not the color's distribution. The color is used to identify the target cards, but the permutation remains consistent across all cases.

## Q11-005

For action K1, if the two red cards are in the same half (both left or both right), the left red card moves to position 1, and the right red card remains in its original position. If the red cards are split (one in each half), no change occurs. The permutation [0,4,2,3,1,5] applies only when red cards are in the right half, swapping positions 1 and 4 while leaving others unchanged. This rule is validated by in_bucket examples where red cards in same half trigger left-red-to-1 and right-red-stay, and split cases show no change. Counterexamples in cross_feedback contradict the permutation's application in left-half scenarios or split cases, but the skill's core rule (same-half movement, split-invariance) aligns with in_bucket data. The permutation's condition (right-half only) is not universally adhered to in cross_feedback, but the skill's primary rule remains consistent with observed outcomes in the in_bucket set.

## Q11-006

When action K2 is performed, the queue is permuted as [1,2,3,4,5,0], moving the last card to the front and shifting all others right by one position. This rule applies regardless of the initial state, as the permutation consistently rearranges the queue in this manner across all observed transitions.

## Q11-007

When the action is K1 and both red cards are in the first three positions (BOTH_LEFT), the first three elements of the queue are rotated left by one position. The next state is computed by moving the card at position 2 to position 0, the card at position 0 to position 1, and the card at position 1 to position 2, while the remaining elements remain unchanged. This rule is applied only when both red cards are in the first three positions, and the rotation is triggered regardless of other factors. Other cases are left unobserved and open to further analysis. The rule is validated against the in_bucket examples where the condition is met, but contradicted in cross_feedback cases where the condition is not fully met, indicating uncertainty in the rule's application when red cards are split or not both in the first three positions.

## Q11-008

When K3 is pressed (blue color), the queue is permuted as [3,1,2,0,4,5], swapping the card at position 0 with position 3 and moving the blue cards to positions 1 and 3.

## Q11-009

When both green cards are in the left half (positions 1-3), K2 moves the last card to the front, shifting the rest right. The next state is a permutation where the last element becomes the first, followed by the original first five elements in order.
