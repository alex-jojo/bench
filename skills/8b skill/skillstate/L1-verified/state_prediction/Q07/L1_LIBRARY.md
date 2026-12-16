# L1 Skill Library

## Q07-001

When the action is K3 and both G cards are in the right half (positions 4-6), the permutation [0,1,2,4,5,3] is applied, rotating the last three elements right by one. This condition ensures the rearrangement rule is triggered based on the inspected color's position.

## Q07-002

When the two blue cards are split (one in left half, one in right), pressing K1 swaps positions 2 and 5.

## Q07-003

When the action is K3, the next_state is obtained by swapping the elements at positions 2 and 5 (zero-based) of the before state, regardless of their colors or positions, following a fixed permutation [0,1,5,3,4,2].

## Q07-004

When the action is K2 and both R cards are in the right half (positions 4-6), the next state is obtained by applying the permutation [0,2,3,4,5,1] to the before state. This rule is consistent with 8 positive examples and contradicted by 5 counterexamples where the R cards were not both in the right half or the permutation did not produce the observed next_state. The uncertainty remains for cases where the R cards are split between halves or the permutation fails to match the next_state despite both R cards being in the right half.

## Q07-005

When the action K1 is pressed, if both blue cards are in the right half (positions 4-6), swap positions 2 and 4. Otherwise, leave the queue unchanged. If the blue cards are split, swap positions 3 and 6. If both are in the left half, swap positions 1 and 3. The rule separates cases based on the distribution of blue cards, ensuring specific swaps for each configuration while leaving the queue unchanged for other scenarios. However, the evidence shows inconsistencies in the observed changes, leaving some cases unobserved and uncertain. The skill remains consistent with the in_bucket examples but contradicts cross_feedback cases where changes occur despite non-right-half blue card positions. The exact update depends on the blue card distribution, but the rule's application is not fully validated by all evidence.

## Q07-006

When both green cards are in the first three positions (BOTH_LEFT), pressing K3 rotates the queue left by one position, using permutation [2,3,4,5,6,1]. This rule matches all in_bucket examples where green cards are both in positions 1–3. Cross_feedback examples either violate the BOTH_LEFT condition or show unrelated states, leaving the rule unchallenged. Uncertainty remains for untested cases outside the observed data.

## Q07-007

When the action is K1 and both blue cards are in the first three positions (BOTH_LEFT), the next state is computed by applying the permutation [3,0,1,2,4,5].

## Q07-008

When the action is K2, the next_state is the permutation of the before state with the permutation [4,0,1,2,3,5].

## Q07-009

When the action is K2 and both R cards are in the left half (positions 0-2), the next state is obtained by swapping the cards at positions 0 and 4, leaving the rest unchanged.
