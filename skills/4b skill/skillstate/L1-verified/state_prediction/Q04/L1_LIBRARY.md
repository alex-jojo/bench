# L1 Skill Library

## Q04-001

When the action is K1, the effect is to swap the fourth and sixth elements (indices 3 and 5) in the queue, regardless of the positions of the red cards, as the permutation [0,1,2,4,5,3] consistently repositions these elements across all observed transitions.

## Q04-002

When K3 is pressed, if the two blue cards are split (one in positions 1-3 and one in 4-6), the action swaps the cards in positions 3 and 5. This is determined by checking the before state for blue cards' positions, and applying the permutation [0,1,2,5,4,3] to generate the next_state. The rule is validated by ensuring the split condition is met before swapping, and counterexamples where the condition is not met are excluded.

## Q04-003

When the two red cards are split (one in the left half, one in the right), the right red card is moved to the left half, and the left red card is moved to the right half. The exact positions are determined by the current positions of the red cards.

## Q04-004

When K2 is pressed, if the two green cards are in SPLIT (one in positions 1-3 and one in 4-6), swap the third and sixth positions in the queue.

## Q04-005

When K3 is pressed, the two blue cards are moved to positions 2 and 3 if both are in the right half (positions 4-6), or to positions 2 and 4 if split (one in each half). The rest of the cards follow the permutation [0,2,3,4,5,1]. The rule is consistent with the in_bucket examples but contradicted in cross_feedback cases, suggesting the permutation may not universally apply. The split and right-half rules are robust, while permutation adherence varies, leaving the rest of the cards' behavior unverified. The skill is revised to reflect the split and right-half rules, with the permutation as a secondary, possibly incomplete, component.

## Q04-006

When the action is K2, the two green cards are always swapped, regardless of their positions. The condition is that the action is K2. The update swaps the green cards, moving them to adjacent positions (e.g., swapping positions 1 and 2, 3 and 4, etc.), leaving other cards unchanged. This rule aligns with the in_bucket examples (same-half swaps) and contradicts the original rule's 'no swap on split' claim, which is invalid based on counterexamples showing split green cards are swapped. The revised rule ensures consistency with all observed outcomes, including cross_feedback cases where split green cards are swapped. Other cases remain unobserved and open to future validation.

## Q04-007

When both blue cards are in the left half (positions 0-2), the first three elements are rotated right by one.

## Q04-008

When action K2 is performed, the queue is rotated such that the last element (index 5) moves to the front, and all other elements shift right by one position. This results in a permutation [5,0,1,2,3,4], which is a consistent rotation rule for K2 regardless of the state's color distribution or card positions.

## Q04-009

When K1 is pressed, the queue is rotated such that the last card moves to the front and the first card moves to the end, resulting in a permutation [5,1,2,3,4,0]. However, this rule applies only when both red cards (R) are in positions 4–6 (BOTH_RIGHT). If the red cards are split or in the left half, the rotation rule fails, and the observed next_state does not match the claimed permutation. The condition on 'before' is that both R cards must be in the right half (BOTH_RIGHT) for the rotation to occur. The exact update is: move the last card to front and first to end, preserving unaffected values. Other cases remain unobserved.
