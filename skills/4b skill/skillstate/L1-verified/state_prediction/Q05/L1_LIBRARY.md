# L1 Skill Library

## Q05-001

When both blue cards are in the left half (positions 0-2), swap the cards at positions 2 and 4 to form the next state.

## Q05-002

When the action is K3, the permutation swaps the first G card to position 1 and the second G card to position 6 if both are in the same half (BOTH_LEFT or BOTH_RIGHT). The exact update is [0,2,3,4,5,1]. The condition is: if the color is G and both cards are in the same half, move the first G to position 1 and the second G to position 6. This rule aligns with in_bucket examples and separates them from cross_feedback counterexamples where the G cards are split or the permutation differs. Other cases remain unobserved.

## Q05-003

When the action is K2, swap the cards at positions 2 and 5 in the queue regardless of the red cards' positions. This rule aligns with all in_bucket examples and cross_feedback counterexamples, where positions 2 and 5 are consistently swapped, contradicting the original claim of swapping positions 1 and 3. The original skill's rule is invalid, as evidenced by the consistent failure of the claimed action in cross_feedback cases. The correct update swaps positions 2 and 5, preserving unaffected values (positions 1, 3, 4, 6). The condition on 'before' is that the action is K2, and the exact update is to swap positions 2 and 5 in the queue. Other cases remain unobserved and open.

## Q05-004

When the action is K2 (red) and the two red cards are split (one in the first half and one in the second half), the next state is formed by swapping the elements at positions 1 and 4 in the queue.

## Q05-005

When K1 is pressed and the two blue cards are split (one in each half), the queue is rotated left by one position, moving the last card to the front. The split is determined by the positions of the blue cards: one in positions 1-3 and one in 4-6. If the split is not present, the rule does not apply, and the action has no effect beyond the press cost. Cross examples where the split is not actually present are invalid counterexamples, as the rule only applies to true splits. The rule is consistent with in_bucket examples and correctly separates cases where the split occurs from those where it does not. Other cases remain unobserved and open to further analysis.

## Q05-006

When both blue cards are in the second half of the queue (positions 4-6), the first blue card is moved to the first position, and the second blue card remains in its original position. This is determined by checking if both blue cards are in the second half (0-based indices 3-5) before the action. The next state is computed by swapping the first blue card with the first position and leaving the second blue card unchanged.

## Q05-007

When K3 is pressed, the card at position 3 is moved to position 0 and the card at position 0 is moved to position 3. This action is triggered regardless of the color distribution, as the permutation [3,1,2,0,4,5] consistently swaps positions 0 and 3 across all observed transitions.

## Q05-008

When the action is K3 (green), the queue is rearranged by moving the card at position 4 to the front (index 0), the card at position 0 to index 1, and shifting the remaining cards in order (positions 2-5 remain as original indices 1-3 and 5). This results in a permutation [4,0,1,2,3,5], which is consistently applied across all observed transitions for K3.

## Q05-009

When the action is K2, the next state is formed by moving the last card to the front and shifting the rest to the right, resulting in a permutation [5,0,1,2,3,4]. However, this rule is only valid when both R cards are in the first half (positions 1-3). If the R cards are split or both in the second half, the rule changes to move the last R card to the front if it's in the second half, or swap the R cards if split. The correct condition is that when both R cards are in the first half, the last card is moved to front; otherwise, the rule is undefined and may vary based on R card positions. The skill's claim is inconsistent with cross-feedback examples, indicating the need for a revised rule based on R card positions rather than a fixed permutation rule for K2.
