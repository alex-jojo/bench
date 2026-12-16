# L1 Skill Library

## Q01-001

When the action is K3, the rightmost green card is swapped with the last card in the queue. This rule applies only when the rightmost green card is in positions 4-6 (right half). The condition is that the action is K3, and the rightmost green card is in the right half. The rule is contradicted by multiple counterexamples where the swap did not occur as expected, leaving the behavior inconsistent in some cases. The exact update remains uncertain due to conflicting observations.

## Q01-002

When the action is K3 and the two green cards are both in positions 4-6 (indices 3-5), swap them.

## Q01-003

When K1 is pressed, if both red cards are in the right half (positions 3-5), swap them by exchanging the cards at positions 3 and 4. This rule applies when the two red cards are both in the right half, and the action swaps their positions to achieve the observed permutation.

## Q01-004

When K3 is pressed, the second G card (the one with the higher position in the queue) is moved to the end of the queue.

## Q01-005

When the action is K3, if both green cards are in the same half (positions 1-3 or 4-6), swap their positions. If split (one in each half), move the right green card to the end of the second half. Otherwise, leave the queue unchanged. This rule aligns with observed outcomes in positive examples (in_bucket) and addresses counterexamples (cross_feedback) by consistently moving the right green card to the end of the second half during splits, ensuring predictable transformations based on card positions and alignment with recorded results.

## Q01-006

When the two blue cards are in positions 2 and 3 (third and fourth), applying K2 swaps them. Otherwise, the rule is left open.

## Q01-007

When K2 is pressed, swap the two blue cards in the queue. This action consistently swaps the two blue cards regardless of their positions, as evidenced by the pattern of swapping blue cards in all cross_feedback examples. The inspection color B for K2 indicates the action targets blue cards, and the observed swaps confirm this behavior across all recorded transitions. The initial claim of fixed-position swaps was incorrect, as the correct rule depends on identifying and swapping the two blue cards wherever they appear in the queue.

## Q01-008

When the two blue cards are in positions 3 and 5, applying K2 swaps them at those indices. If they are in other positions, the action moves the rightmost blue card to the end of the queue. This rule separates the in_bucket examples (where swapping occurs) from cross_feedback counterexamples (where movement occurs instead). Uncertainty remains for cases not explicitly tested. The update preserves other card positions while applying this conditional behavior.

## Q01-009

When the action is K2, if the two B cards are in positions 2 and 3, swap them to positions 2 and 6. If they are in positions 4 and 5, swap them to positions 4 and 6. Otherwise, leave the state unchanged.

## Q01-010

When using K1, if both red cards are in the first three positions (BOTH_LEFT), swap the two red cards. The permutation swaps the two red cards, leaving other cards unchanged. If only one red card is in the first three positions, no swap occurs. If both red cards are in positions 4-6 (BOTH_RIGHT) or split, no swap occurs. The action only affects the two red cards in the first three positions when both are present there. The swap exchanges their positions, not necessarily positions 1 and 2 as previously claimed. This rule explains all observed outcomes without contradiction.

## Q01-011

When the action is K2 and both blue cards are in the left half (positions 1-3), move the second blue card to the end of the queue. If the second blue card is already at the end, leave it unchanged. This rule applies only when both blue cards are in the left half and the action is K2, and it does not apply otherwise. The rule is consistent with the in_bucket examples but contradicted by cross_feedback cases where the blue cards are in the left half but the second card does not move to the end. The uncertain case in cross_feedback does not meet the condition (one blue card is in the right half), so it does not test the rule.

## Q01-012

When the action is K2, swap the two blue cards regardless of their positions. Otherwise, leave the queue unchanged.

## Q01-013

When the action is K2, if the two blue cards are in split positions (one in the left half and one in the right half), swap them. Otherwise, leave the state unchanged.

## Q01-014

When the action is K2, swap the two blue cards regardless of their positions.

## Q01-015

When both Red cards are in the first two positions (indices 0 and 1), the action K1 swaps them. Otherwise, the rule is unspecified.

## Q01-016

When action K3 is performed and both G cards are in the first three positions (BOTH_LEFT), move the first card to the end of the queue. This results in a left rotation of the entire queue by one position, shifting all elements left and placing the first element at the end.

## Q01-017

When the action is K1 and both red cards are in the first three positions (BOTH_LEFT), the next state is obtained by reversing the first three elements of the queue, resulting in the permutation [2,1,0,3,4,5].

## Q01-018

When the two red cards are split (one in the left half and one in the right half), the action K1 swaps the first and fourth elements of the queue. Otherwise, the action swaps the two red cards in the queue, regardless of their positions. If there are no red cards, the action has no effect.

## Q01-019

When the action is K2 and the card at position 4 is blue, the next state is formed by moving the card at index 3 to position 0, shifting the first three cards right while keeping the rest unchanged.

## Q01-020

When action K1 is performed and the inspected color (red) is split, move the right card to the front, displacing the original first card to position 1 and shifting others right. This results in the permutation [x,0,1,2,3,4] where x is the original position of the right card. The original rule's specific permutation [4,0,1,2,3,5] only applies when the right card is at position 4. Cross_feedback examples show this rule fails for other positions, indicating the permutation depends on the right card's original position. The skill remains uncertain for cases where the right card is not at position 4.

## Q01-021

When the inspected color (blue) is in a split state (one card in the first three positions and one in the last three positions), the action K2 swaps the two blue cards. This rule applies specifically to the case where both blue cards are positioned such that one is in the first half (positions 0-2) and the other in the second half (positions 3-5), and the action K2 rearranges them by exchanging their positions. Other scenarios remain unobserved and unspecified.

## Q01-022

For action K1, the two red cards are always swapped regardless of their positions (split or same half). This rule aligns with in_bucket examples where split reds triggered swaps, but contradicts cross_feedback cases where swaps occurred even when both reds were in the same half. Uncertainty remains for scenarios not covered by the rule or where multiple interpretations exist. The counts show 3 contradictions and 18 counterexamples, indicating the rule needs refinement for edge cases involving non-red cards or overlapping positions. The exact update requires identifying the specific red cards to swap, which isn't fully captured by the initial first/last element swap logic. Further testing is needed to resolve ambiguities in how the rule applies to different card configurations. The revised condition prioritizes swapping the actual red cards in all positions rather than fixed queue elements, addressing inconsistencies in the original rule. The paragraph must be under 150 words and omit example lists. The JSON must close immediately after the final brace.

## Q01-023

When the two blue cards are split, the action K2 swaps the two blue cards in the queue. If both blue cards are in the same half, no action occurs. This rule consistently explains the positive examples and resolves the counterexamples by focusing on swapping the specific blue cards rather than first/last positions. The initial hypothesis about first/last was incorrect, as counterexamples show the action targets the blue cards directly, not positional swaps. The rule remains uncertain for cases where blue cards are not split, as no evidence addresses this scenario.
