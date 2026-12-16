# L1 Skill Library

## Q05-001

When the action K1 is performed, the cards at positions 3 and 5 are swapped, regardless of their colors. This rule applies unconditionally based on the observed effect across all transitions where the permutation consistently swaps these two positions. Counterexamples show deviations, indicating potential variations or errors in observed states, but the core rule remains consistent with the in_bucket examples.

## Q05-002

When the action is K3, the next state is obtained by applying the permutation [0,2,3,4,5,1] to the before state, which moves the element at index 1 to the end of the queue.

## Q05-003

When action K2 is performed, the next_state is obtained by swapping the cards at positions 1 and 3 (zero-based indices), which corresponds to the permutation [0,3,2,1,4,5]. This rule applies unconditionally for K2 based on the observed transitions, where all before states resulted in this exact permutation regardless of card identities or positions.

## Q05-004

When the action is K2, swap the elements at positions 1 and 4 in the queue.

## Q05-005

When the action is K1, the next_state is the permutation [1,2,3,4,5,0] applied to the before state.

## Q05-006

For action K1, if both blue cards are in the right half (positions 4-6), apply the permutation [3,0,1,2,4,5] to rearrange the queue. Otherwise, leave the rearrangement unspecified. This rule is consistent with all observed examples where both blue cards are in the right half, producing the expected outcomes. No counterexamples were found to contradict this condition, and other cases remain unobserved. The permutation correctly repositions the blue cards to the front while maintaining the relative order of other cards in the left half and right half, aligning with the observed results in all tested scenarios.

## Q05-007

When the action is K3, the next state is obtained by swapping the cards at positions 0 and 3 in the before state, regardless of their colors or positions, resulting in the permutation [3,1,2,0,4,5].

## Q05-008

When the action is K3, the next_state is obtained by applying the permutation [5,1,2,3,4,6] to the before state. This rearrangement swaps the two G cards if they are in split positions, and shifts elements to achieve the specified permutation regardless of their initial positions. However, this rule fails in cases where the G cards are both in the left half (BOTH_LEFT) or both in the right half (BOTH_RIGHT), leading to inconsistent outcomes. The rule is consistent for SPLIT cases but not universally applicable.

## Q05-009

The action K2 applies a permutation that moves the last card to the front, but this rule is contradicted by multiple counterexamples. Positive examples align with this rule, but cross-feedback reveals inconsistent outcomes, indicating an uncertain mechanism for unobserved cases. The exact rearrangement remains unresolved beyond the verified positive examples.
