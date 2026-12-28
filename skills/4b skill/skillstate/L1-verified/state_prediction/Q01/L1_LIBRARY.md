# L1 Skill Library

## Q01-001

When K3 (green) is pressed, the action swaps the two green cards in the queue if they are in the same half (both in positions 1–3 or 4–6). If the green cards are split (one in each half), the action moves the green card in the second half (positions 4–6) to the end. This rule aligns with in_bucket examples and contradicts cross_feedback counterexamples where green cards are moved instead of swapped. The original claim that the action always swaps the last two elements is invalid. The correct rule focuses on green card positions, not fixed indices, to match observed behavior.

## Q01-002

When K3 is pressed, if the two green cards are in the same half (both in positions 1-3 or 4-6), swap their positions. Otherwise, no change occurs. This rule is derived from the consistent swapping of green cards across all observed transitions, which aligns with the 'same half' condition for green cards (K3's inspected color). The original rule incorrectly assumed 'split' as the trigger, but counterexamples show that swaps occur when cards are in the same half. The revised rule addresses this by targeting same-half scenarios, ensuring consistency with both positive examples and counterexamples. The update swaps the two green cards if they are in the same half, preserving unaffected values otherwise.

## Q01-003

For K1, if the two red cards are in the same half (both in positions 1-3 or both in 4-6), swap them. Otherwise, no change. The rule is revised to prioritize same-half swaps over split cases, as counterexamples show the original rule fails when red cards are in the same half but not split. This aligns with observed behavior where non-split red cards are swapped in 25 counterexamples, contradicting the original 'split-only' condition. The revised rule ensures consistency with both positive examples and cross-verified cases, preserving unaffected values while addressing the discrepancy in the original skill's application. The exact update is to swap the two red cards if they are in the same half, otherwise leave the queue unchanged.

## Q01-004

When the card at position 3 (original index 3) is green (G), the action K3 moves it to the end of the queue. The next state is computed by swapping the card at position 3 with the last position, resulting in a permutation [0,1,2,4,5,3].

## Q01-005

When K3 is pressed, if both green cards are in positions 4-6 (1-based), swap them. This rule aligns with in_bucket examples where greens are in 4-6, but cross_feedback cases show violations when condition isn't met. The rule's validity depends on strict adherence to the 4-6 (1-based) condition for both cards, despite inconsistent application in some feedback cases. The rule remains consistent with observed behavior in in_bucket examples but requires validation against cross_feedback to ensure correctness.

## Q01-006

For action K2, if the two blue cards are in SPLIT (one in each half), swap their positions. The rule prioritizes the SPLIT condition over index-based interpretations, ensuring swaps only occur when blue cards are split. Non-SPLIT cases remain undefined by the skill, leaving their behavior unconfirmed.

## Q01-007

When K2 is pressed, if the card in position 2 is blue, swap it with the card in position 5.

## Q01-008

When K2 is used and the two blue cards are split (one in each half), swap them.

## Q01-009

When K2 is pressed, the two blue cards in the queue are swapped regardless of their positions, resulting in a permutation where their indices are exchanged.

## Q01-010

When K1 is pressed, if both red cards are in the left half (positions 0-2), swap them. The next state is computed by exchanging their positions.

## Q01-011

When K2 is pressed and both blue cards are in the left half (positions 0-2), move the second blue card (the one at position 2) to the end of the queue. This results in the permutation [0,2,3,4,5,1] by swapping the blue card at position 2 with the card at position 5. The rule fails in cases where the second blue card is not at position 2, such as when blues are at positions 0 and 1. The skill's original claim incorrectly assumes the second blue is at position 1, but the correct action depends on the actual positions of the blues in the left half. The revised rule aligns with counterexamples by targeting the second blue in the left half, not position 1. The skill's condition is insufficient to distinguish valid cases from counterexamples, leaving uncertainty about how to identify the 'second blue' in all scenarios. The rule is updated to move the second blue in the left half, but the exact position depends on the specific arrangement, which the original rule failed to account for.

## Q01-012

When using K2 (blue) and the two blue cards are in split positions (one in each half of the queue), swap the two blue cards. The next state is computed by exchanging the blue cards at their current positions in the queue, not by fixed indices. The rule applies only if the blue cards are in split positions (one in each half). If the blue cards are not split, no action is taken. The action is defined by the positions of the blue cards, not by fixed indices. This rule is validated by the in_bucket example and contradicts the original rule's fixed index specification, which was the source of all counterexamples.

## Q01-013

When K2 is pressed and the two B cards are split (one in positions 1-3 and one in 4-6), swap the two B cards in the queue without specifying positions. The action must directly exchange the two B cards when they are split, regardless of their specific positions in the queue. This rule aligns with the in_bucket example where B cards at positions 3 and 5 are swapped to 3 and 5, and with cross_feedback cases where the split condition is met but the rule's original position-based swap is invalid. The counterexamples contradict the original rule's position-specific swap (1 and 4), but the correct action is to swap the two B cards when split, not to target specific positions. The rule's condition (split B cards) is valid, but the action must be generalized to swap the two B cards, not positions 1 and 4. This resolves inconsistencies in the cross_feedback data where the original rule's action fails to match the actual swaps performed in valid split scenarios.

## Q01-014

When the two blue cards are in positions 2 and 6, K2 swaps them. If the blue cards are in other positions, K2 does not swap them. The rule applies only when the blue cards are in positions 2 and 6, and the action is K2. Other cases are not covered by this rule, leaving them open for further analysis. The original skill's condition was incorrect, as evidenced by counterexamples where blue cards were not in positions 1 and 5 but were still swapped. The correct condition is based on the in_bucket examples and cross_feedback analysis, which show that swapping occurs only when blue cards are in positions 2 and 6. Other scenarios are not governed by this rule and remain unobserved.

## Q01-015

For action K1, if both red cards are in positions 0-2 (BOTH_LEFT), swap the first two elements. The next state is a permutation where the first two cards are swapped, confirmed by all transitions where red cards are in the left half.

## Q01-016

When K3 is pressed, the queue is shifted left by one, moving the last card to the front. This applies when the action is K3, and the next state is determined by the permutation [1,2,3,4,5,0], which shifts all elements left by one position.

## Q01-017

When both R cards are in the left half (positions 0-2), K1 swaps them, reversing the first three elements and keeping the rest unchanged.

## Q01-018

For action K1, when two red cards are present, if both are in positions 4 through 6 (BOTH_RIGHT), move the second red card to the end. If they are in positions 1 through 3 (BOTH_LEFT), swap their positions. If split (one in each half), move the red card in the right half to the end. This rule aligns with in_bucket examples and resolves cross_feedback contradictions by prioritizing positional grouping over arbitrary swaps, ensuring consistency with observed outcomes where red cards in the right half are moved to the end rather than swapped. The rule distinguishes between left/right splits and enforces specific actions based on their initial placement, avoiding inconsistent results in counterexamples.

## Q01-019

When K2 is pressed and both blue cards are in the second half (positions 3-5), the card at position 3 is moved to the front, resulting in the permutation [3,0,1,2,4,5].

## Q01-020

When red cards are split (SPLIT), K1 moves the right red to front and left red to position 2. The rule applies only when split; otherwise, K1's action is undefined. The in_bucket example confirms this, while cross_feedback counterexamples show violations when conditions aren't met, but the rule aligns with valid cases where split is true.

## Q01-021

When using K2 (blue) and the two blue cards are split (one in each half), swap their positions.

## Q01-022

When action K1 is performed, if both red cards are present in the queue, the red card at index 5 is moved to the front, shifting all other cards right by one position. This results in a permutation where the red card at index 5 becomes the first element, followed by the remaining cards in their original order.

## Q01-023

When the action is K2, swap the two B cards in the queue, regardless of their positions. The color B (assigned to K2) indicates a swap between the two B cards, not necessarily at the ends. This rule aligns with in_bucket examples where B cards are at ends and counterexamples where B cards are in the middle, as the action consistently swaps the two B cards regardless of their location. The original rule requiring B cards to be at ends is invalid, as counterexamples demonstrate the action is applied irrespective of B card positions. The correct condition is to identify and swap the two B cards in the queue upon K2 action, ensuring the rule holds across all observed cases.
