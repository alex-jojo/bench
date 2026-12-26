# L1 Skill Library

## Q01-001

When K3 is pressed, if both green cards are in positions 4-6 (BOTH_RIGHT), swap them; otherwise, if exactly one green card is in the right half (positions 4-6), move it to position 6. This rule aligns with all in_bucket cases where green cards in positions 4-6 are either swapped or moved to position 6, while counterexamples show violations when the rule incorrectly specifies position 5 or narrower right-half ranges. However, the rule does not address cases where no green cards are in the right half, leading to unobserved behavior in uncertain scenarios.

## Q01-002

When K3 is pressed and both green cards are in the second half (positions 4-6), the two green cards are swapped. This is the rearrangement rule for K3 in the BOTH_RIGHT case.

## Q01-003

When the two red cards (inspected by K1) are both in the right half (positions 4-6), pressing K1 applies a left rotation to the right half, resulting in the permutation [0,1,2,4,5,3]. This rearrangement moves the element at position 4 to position 6, the element at position 5 to position 4, and the element at position 6 to position 5, while leaving the first three positions unchanged. The condition is validated by consistent examples where both reds are in positions 4-6 and the action applies the rotation, while counterexamples show changes contradicting the rule when the condition is unmet.

## Q01-004

When pressing K3, if the two green cards are split (one in positions 1-3 and one in positions 4-6) and the green card in the second half is specifically in position 4, apply the permutation [0,1,2,4,5,3], which moves the green card in position 4 to the end and shifts subsequent cards left. This rule is supported by consistent in_bucket examples where the green card in the second half was in position 4 and split conditions were met. Counterexamples often violated the position 4 requirement or the split condition, leading to incorrect permutations. The rule's specificity to position 4 and split ensures it distinguishes valid cases from invalid ones.

## Q01-005

The correct condition for K3 is that it swaps green cards when both are in the right half (positions 4-6) and moves the right green card to the end when they are split (one in left, one in right). The original rule of swapping positions 3 and 5 is invalid, as counterexamples show swaps occur in different positions. In_bucket examples align with swapping green cards in the right half, while cross_feedback counterexamples confirm that split cases move the right green card to the end, not swapping positions 3 and 5. This rule separates observed cases: when green cards are in the right half (both in 4-6), they are swapped; when split (one in left, one in right), the right one is moved to the end. Other cases (both in left) remain unobserved.

## Q01-006

The rule is that when the action is K2 and the two B cards are in SPLIT positions (one in the first three and one in the last three), swap them. This is supported by the in_bucket example where B cards at positions 3 and 4 (split) were swapped. However, counterexamples show that when B cards are not split (e.g., both in first or second half), K2 sometimes moves a B card to the end, violating the rule. The condition separating valid cases from counterexamples is the SPLIT status of B cards. When split, swapping occurs; otherwise, the action may involve moving a B card, which is not covered by the initial rule. Uncertainty remains about the exact behavior when B cards are not split.

## Q01-007

When pressing K2, if both blue cards are in the left half (positions 1-3), the cards at positions 2, 3, 4, and 5 are rotated left by one, resulting in the permutation [0,1,3,4,5,2].

## Q01-008

When the action is K2 and the two blue cards are in a split configuration (one in the first half and one in the second half of the queue), swap their positions. This results in the next state where the blue cards have exchanged places, while the rest of the queue remains unchanged.

## Q01-009

When K2 is pressed and the two B cards are split between left and right halves (one in positions 1-3 and one in 4-6), swap their positions. This condition is testable by checking if the two B cards are in split positions, and the next state is computed by exchanging the two B cards in the queue.

## Q01-010

The original rule for K1 swaps both red cards only when they are both in the left half (positions 0-2), supported by two in_bucket examples. However, 27 counterexamples show swaps occurring when red cards are split or both in the right half, contradicting this condition. While the rule holds for cases where both reds are in the left half, it fails otherwise. This inconsistency suggests the condition is incomplete, as counterexamples reveal swaps under configurations not covered by the original rule. Further data is needed to clarify whether additional conditions (e.g., split positions, right-half swaps) are valid or if the rule applies universally regardless of red card positions.

## Q01-011

When K2 is pressed and both blue cards are in the left half (positions 1-3), the second blue card (the one in the higher position) is moved to the end of the queue, while the rest of the cards remain unchanged. This rule aligns with both the in_bucket examples and the counterexamples, where moving the second blue card to position 6 consistently produces the observed next_state. The previously stated permutation [0,2,3,4,5,1] is invalid, as counterexamples show it fails when blue cards are in positions 2-3, whereas the move rule holds universally in such cases.

## Q01-012

When K2 is pressed, if the two blue cards are split between the first and second halves of the queue (one in positions 0-2 and one in positions 3-5), swap their positions. This rule is supported by the in_bucket example where pressing K2 caused a swap of blue cards at indices 1 and 3, resulting in [0,3,2,1,4,5]. However, cross_feedback counterexamples show that when blue cards are both in the first or second half, pressing K2 sometimes moves one to the end, which does not contradict the rule since it only specifies behavior for split cases. The rule remains valid for split scenarios, while non-split cases are not addressed by the current condition.

## Q01-013

When K2 is pressed and the two blue cards are in split positions (one in the left half and one in the right half of the queue), swap their positions. The next state is computed by exchanging the positions of the two blue cards, leaving all other cards unchanged.

## Q01-014

When the action is K2, if the two blue cards are in positions 1 and 5 (zero-based indices), swapping them results in the next state with permutation [0,5,2,3,4,1]. This rule applies when the inspected color (blue for K2) has both cards located at these specific positions, as observed in all provided transitions.

## Q01-015

When pressing K1, if both red cards are in the left half (positions 0-2), swap their positions; otherwise, no change. This rule applies to the observed transitions where the red cards were both in the left half, leading to the permutation [1,0,2,3,4,5]. The condition is testable by checking the positions of both red cards in the before state.

## Q01-016

When pressing K3, if both green cards are in the left half (positions 0-2), the queue is permuted by shifting all elements right, moving the first element to the end (permutation [1,2,3,4,5,0]). This applies to the observed cases where the green cards are both in the left half, and the effect is consistent across all transitions provided. Other conditions (e.g., green cards split or both in the right half) are not covered by the current examples and remain tentative.

## Q01-017

When pressing K1, if both red cards are in the left half (positions 0-2), swap the first and third cards (indices 0 and 2) to produce the permutation [2,1,0,3,4,5]. This condition is met when the inspected color R has both cards in the left half, triggering the swap rule for K1. The in_bucket examples confirm this rule, while cross_feedback counterexamples either involve unmet conditions or unrelated swaps. The rule remains valid for the observed cases where both reds are in the left half.

## Q01-018

When pressing K1, if the two red cards are split between the first three and last three positions (SPLIT), the permutation [3,0,1,2,4,5] is applied, moving the fourth card to the front and shifting the first three cards right by one while keeping the last two unchanged.

## Q01-019

When K2 is pressed and the two blue cards are in positions 4-6 (BOTH_RIGHT), the leftmost blue card (at index 3) is moved to the front, resulting in the permutation [3,0,1,2,4,5].

## Q01-020

When pressing K1, if the two red cards are in a SPLIT configuration (one in positions 1-3 and one in positions 4-6), the system swaps the first card (position 0) with the fifth card (position 4). However, counterexamples demonstrate that this rule is inconsistently applied. For instance, in cases where red cards are SPLIT, the action often swaps positions 3 and 4 or moves the right red card to the front without adhering to the specified positions. The in_bucket example confirms the rule's intended behavior, but cross_feedback reveals discrepancies, suggesting the actual mechanism may involve different rearrangement logic or additional conditions not captured by the current hypothesis.

## Q01-021

When K2 is pressed and the two blue cards are split between the first and second halves of the queue, swap their positions. This rule applies when the inspected color (blue) has one card in positions 0-2 and the other in positions 3-5, triggering a swap between their current positions.

## Q01-022

When the action is K1 and the two R cards are in SPLIT positions (one in the first three and one in the last three), the R card from the second half is moved to the front, preserving the order of the remaining cards. This rule matches the in_bucket examples but is contradicted by cross_feedback cases where the permutation [5,0,1,2,3,4] fails to apply consistently, indicating the original skill's permutation claim is invalid. The revised condition aligns with observed behavior in supported cases but leaves unobserved scenarios unresolved due to conflicting evidence.

## Q01-023

When pressing K2, if the two blue cards are split (one in positions 0-2 and the other in 3-5), swap the two blue cards. This rule aligns with in_bucket examples where split blue cards at positions 0 and 5 resulted in swapping first/last (which are the blue cards). Cross_feedback counterexamples show that when blue cards are split (e.g., positions 2 and 4), they are swapped rather than first/last, confirming the rule applies to swapping the blue cards regardless of their exact positions within the split halves.
