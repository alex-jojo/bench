# L1 Skill Library

## Q07-001

When K3 is pressed, the permutation applied depends on the positions of the two green cards. If both green cards are in positions 4-6 (BOTH_RIGHT), the permutation [0,1,2,4,5,3] is used. If they are split between positions 1-3 and 4-6 (SPLIT), the permutation [0,1,5,3,4,2] is applied instead. This explains why the initial rule failed for counterexamples where green cards were in SPLIT positions, as the permutation rule varies based on their spatial configuration.

## Q07-002

When the two blue cards are split (one in the first half and one in the second half), apply the permutation [0,1,3,4,5,2], which moves the third element to the fourth position, the fourth to the fifth, the fifth to the sixth, and the sixth to the third position, effectively rotating the last four elements while keeping the first two unchanged.

## Q07-003

When action K3 is performed and the two green cards are split (one in the left half, one in the right half), swap the cards at positions 2 and 5 (zero-based indices 2 and 5) to generate the next state.

## Q07-004

When K2 is pressed and both red cards are in the right half (positions 4-6), apply the permutation [0,2,3,4,5,1], which moves the first red card to position 3 and the second red card to position 4 while keeping other cards in their relative order except for swapping the first and second red cards with positions 2 and 1 respectively. This rule is supported by nine consistent examples where the red cards were in positions 4-6 and the permutation correctly rearranged them. The counterexample confirms the rule's condition is unmet when red cards are in the left half, and the uncertain case remains unexplained as the rule does not apply there. No contradictions were observed.

## Q07-005

When the action is K1 and the blue cards are in the right half (positions 4-6), the next state swaps positions 1 and 3 (zero-based indices 1 and 3) of the before state. This rule is supported by in_bucket examples where blue cards were in the right half and the swap occurred as described. Counterexamples in cross_feedback involve blue cards not in the right half (split or left), where the rule does not apply, leaving their behavior unexplained but not contradicting the stated condition. The skill remains valid for the specified scenario, with other cases left open for further analysis.

## Q07-006

When K3 is pressed and the two green cards are in the first three positions (BOTH_LEFT), the queue is rotated left by one, resulting in a permutation [1,2,3,4,5,0], where the first element moves to the end and the rest shift left.

## Q07-007

When the two blue cards are in the first half (positions 0-2), pressing K1 swaps the card at position 3 to the front, followed by the original positions 0-2, then positions 4-5 remain unchanged. This rearrangement is consistent across all observed transitions where both blue cards are in the first three positions, resulting in the permutation [3,0,1,2,4,5].

## Q07-008

When the two red cards are split (one in positions 1-3 and one in positions 4-6), pressing K2 applies the permutation [4,0,1,2,3,5], moving the fifth card (original position 4) to the front, followed by the original first, second, third, fourth, and sixth cards in order. This rule is consistently applied in all 24 in_bucket examples where the split condition is met, with no contradictions. The cross_feedback example is uncertain because it fails the split condition, confirming the rule's dependency on the split state.

## Q07-009

When action K2 is performed and both red cards are in the left half (positions 1-3 in 1-based), the first and fifth cards (0-based indices 0 and 4) are swapped, while the rest remain unchanged.
