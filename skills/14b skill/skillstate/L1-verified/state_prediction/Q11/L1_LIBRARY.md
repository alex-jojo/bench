# L1 Skill Library

## Q11-001

When K1 is pressed and both red cards are in the left half (positions 1-3), the last three elements (positions 4-6) are rotated cyclically: the card at position 4 moves to position 5, position 5 moves to position 3, and position 3 moves to position 4. This rearrangement applies consistently whenever both red cards are in the left half, as observed in all provided transitions where the effect matches the permutation [0,1,2,4,5,3].

## Q11-002

When the two G cards are split (one in the first three positions and one in the last three positions), pressing K2 swaps the cards in positions 3 and 5 (zero-based indices), resulting in the permutation [0,1,2,5,4,3]. This rule applies because all observed transitions under K2 involve split G cards and consistently result in the same swap.

## Q11-003

When the two blue cards are in the right half (positions 4-6), pressing K3 swaps the cards at positions 3 (zero-based index 2) and 6 (zero-based index 5), applying the permutation [0,1,5,3,4,2]. This rule applies unconditionally to all such cases, as observed in all transitions where both blue cards were in the right half, resulting in the specified permutation.

## Q11-004

When the action is K3 and the two blue cards are split (one in positions 1-3 and one in positions 4-6), the next state is computed by applying the permutation [0,2,3,4,5,1]. This rule holds in all consistent examples where blue cards are split, as evidenced by 24 consistent cases with no contradictions. The uncertain case in cross_feedback involves non-split blue cards (both in positions 4-6), which falls outside the explicitly stated condition, leaving their behavior unaddressed by this rule.

## Q11-005

When K1 is pressed and both red cards are in the right half (positions 4-6), swap the cards at positions 2 and 5 (original positions 2 and 5, indices 1 and 4) in the queue.

## Q11-006

When K2 is pressed and both green cards are in positions 4-6 (BOTH_RIGHT), the queue is rotated left by one, moving the first element to the end. This is confirmed by in_bucket examples where the condition holds and the rotation occurs. Cross_feedback counterexamples involve scenarios where green cards are not both in positions 4-6, making them irrelevant to the rule's validity. The rule remains consistent with the provided data as it applies only when the condition is met, and no contradictions exist within the observed cases.

## Q11-007

When pressing K1, if the two red cards are split (one in positions 0-2 and one in 3-5), the first three cards are rotated left by one position (positions 2→0, 0→1, 1→2), while the last three remain unchanged, resulting in the permutation [2,0,1,3,4,5]. This applies to all observed transitions where the red cards are split, as confirmed by analyzing the before and next_state positions in the provided data.

## Q11-008

When the two blue cards are in the front half (BOTH_LEFT), pressing K3 applies the permutation [3,1,2,0,4,5], swapping the first and fourth positions and rearranging the first three elements as [3,1,2], while leaving the last two positions unchanged.

## Q11-009

When pressing K2, if both green cards are in the first two positions (BOTH_LEFT), the last card moves to the front, and the rest shift left, resulting in the permutation [5,0,1,2,3,4]. This is confirmed by six transitions where green cards are in positions 0 and 1, triggering the rule. Counterexamples show changes occur even when green cards are not in the first two positions (SPLIT or BOTH_RIGHT), but the rule explicitly applies only to the BOTH_LEFT case. The remaining cases lack sufficient evidence to confirm or refute the rule, leaving their outcomes open.
