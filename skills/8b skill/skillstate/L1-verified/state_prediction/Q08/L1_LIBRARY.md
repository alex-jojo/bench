# L1 Skill Library

## Q08-001

When action K1 is performed and both green cards are in the first three positions (BOTH_LEFT), the next state is computed by applying the permutation [0,1,3,4,5,2], which moves the second green card from position 2 to 5 while keeping the first green card in position 1. Other configurations are not specified here.

## Q08-002

When the action is K2, the next_state is the before_state with the cards in positions 2 through 6 rotated right by one position (position 6 moves to position 2). This rule is supported by all cross_feedback examples, where the observed changes match the rotation pattern. The original claim of swapping positions 2 and 4 is invalid, as counterexamples show systematic shifts rather than swaps. The rotation rule consistently explains the data without contradictions, making it the correct condition for K2's effect. No other rule fits the evidence as reliably, so this is the validated skill update.

## Q08-003

When the action is K2 and the two red cards are split (one in the first three positions and one in the last three positions), the next state is obtained by applying the permutation [0, 2, 3, 4, 5, 1] to the before state.

## Q08-004

When the action is K3 and the two blue cards are in positions 0-2 (BOTH_LEFT), the next state is obtained by swapping the cards at positions 1 and 5 (0-based indices). The rule applies only when the blue cards are both in the first three positions. Other configurations (split or right) are unobserved and left open. The cross-feedback counterexample fails because the blue cards were split, not BOTH_LEFT, making it an invalid test of the rule. The uncertain case also lacks the required condition, so it does not contradict the skill.

## Q08-005

When the action is K3 and both blue cards are in the second half (positions 4-6), the next state is obtained by rotating the first three elements of the queue using permutation [2,0,1,3,4,5].

## Q08-006

When the action is K2, the next_state is a permutation where the element at original index 3 moves to position 0, and elements at positions 0, 1, 2 shift left to positions 1, 2, 3, while positions 4 and 5 remain unchanged. This rule applies unconditionally for K2 based on the consistent pattern observed across all transitions.

## Q08-007

When applying action K1, if the green cards are split (one in each half of the queue), swap the elements at positions 0 and 3; otherwise, leave the state unchanged.

## Q08-008

When the action is K1, the next_state is obtained by swapping the elements at positions 0 and 3 if the two G cards are split (one in the left half and one in the right half). For cases where both G cards are in the right half, the permutation [4,0,1,2,3,5] is applied. Other cases remain unobserved and are left open. This rule aligns with the cross_feedback counterexamples and reproduces the in_bucket examples where applicable, despite discrepancies in some instances due to unobserved conditions or exceptions.

## Q08-009

When the action is K3, the next state is a left rotation of the current state by one position, resulting in the permutation [5,0,1,2,3,4]. This rule applies regardless of the positions of the blue cards, as all observed transitions for K3 exhibit this consistent permutation.
