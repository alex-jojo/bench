# L1 Skill Library

## Q09-001

When pressing K3, if both green cards are split (SPLIT), the queue is rearranged by applying permutation [0,1,3,4,5,2]. For BOTH_LEFT and BOTH_RIGHT cases, no consistent rule is determined from the examples. Previous claims about unchanged queues for BOTH_LEFT were contradicted by counterexamples showing changes. The effect for BOTH_RIGHT remains unverified due to insufficient data.

## Q09-002

When both red cards are in the left half (positions 1-3), pressing K1 swaps the cards at positions 2 and 5 (indices 2 and 5), applying the permutation [0,1,5,3,4,2]. This rule is derived from consistent observation across all provided transitions where the condition holds, with no conflicting cases in the data.

## Q09-003

When K2 is pressed and both blue cards are in the first three positions (BOTH_LEFT), the permutation [0,2,3,4,5,1] is applied, moving the card originally at position 1 to position 5 and the card at position 2 to position 1, while keeping the first card unchanged. This rearrangement consistently swaps the second and third positions into the first and fifth positions respectively, leaving the rest of the queue in order.

## Q09-004

When pressing K3, if both green cards are in the right half (positions 4-6), swap the cards at positions 1 and 3 (0-based indices 1 and 3) to form the next state.

## Q09-005

When both red cards are in the right half (positions 4-6), pressing K1 applies the permutation [1,2,3,4,5,0], moving the first element to the end of the queue.

## Q09-006

When the action is K2 and both blue cards are in the right half (positions 4-6), the first three positions are permuted as [2,0,1] while the last three remain unchanged.

## Q09-007

When action K1 is performed and the two red cards are split (one in the first half and one in the second half of the queue), the next state is determined by the permutation [3,0,1,2,4,5], which swaps the first element with the fourth, shifts the second and third elements forward, and leaves the last two elements unchanged.

## Q09-008

When K3 is pressed and both green cards are in the left half (positions 0-2), the permutation [4,0,1,2,3,5] is applied, moving the card at position 4 to the front, shifting the first four cards right by one, and leaving the last card unchanged.

## Q09-009

When K2 is pressed and the two blue cards are split (one in positions 1-3 and one in 4-6), the permutation [4,1,2,3,0,5] swaps positions 0 and 4. This rule holds for all 15 consistent examples where the split condition is met. The counterexample is invalid because it involves non-split blue cards (both in positions 1-3), violating the explicit requirement for the rule to apply. The condition remains valid for split cases, with unobserved non-split scenarios left open.
