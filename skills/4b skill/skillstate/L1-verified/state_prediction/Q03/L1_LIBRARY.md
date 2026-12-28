# L1 Skill Library

## Q03-001

When both B cards are in the left half (positions 1-3), K3 swaps the cards at positions 2 and 4 (indices 2 and 4) in the queue, producing the permutation [0,1,4,3,2,5].

## Q03-002

When the action is K1, the two green cards are swapped if they are in the same half (positions 1-3 or 4-6). If they are split (one in each half), the left green card is moved to the front (position 1), and the right green card is moved to the right half's original position. This rule aligns with in_bucket examples where swaps occur in same-half cases and cross_feedback counterexamples where split cases follow the left-to-front movement without swapping the right card. The condition is based on the green cards' positions relative to the queue's halves, with no exceptions observed in the evidence. The update preserves unaffected values, ensuring the left green card's movement and right card's stability in split cases, while swapping same-half pairs.

## Q03-003

When the action is K3 (blue), the rearrangement swaps the cards at positions 1 and 3 (0-based), as supported by 10 in_bucket examples. However, cross_feedback counterexamples (30 instances) show discrepancies, indicating the rule may not universally apply. The in_bucket data consistently aligns with the [0,3,2,1,4,5] permutation, but cross_feedback examples deviate, suggesting either rule exceptions or data inconsistencies. The rule remains valid for observed in_bucket cases but is uncertain for unobserved scenarios due to conflicting evidence.

## Q03-004

When both red cards are in the second half (positions 3-5), swap the cards at positions 1 and 5.

## Q03-005

When K3 is pressed, the first card in the queue is moved to the end, resulting in a left rotation by one position. This applies regardless of the color, as the observed effect consistently shifts the first element to the last position across all transitions.

## Q03-006

When K2 is pressed, the first three elements of the queue are rotated left by one position, while the remaining elements remain unchanged. This is determined by the permutation [2,0,1,3,4,5], which shifts the first three cards left and leaves the rest in place, regardless of the positions of the red cards (associated with K2's color).

## Q03-007

When K1 is pressed, the first three positions of the queue are reversed if the green cards are in the first three positions (BOTH_LEFT). The next state is computed by reversing the first three elements of the permutation, leaving the rest unchanged.

## Q03-008

When K1 is pressed, the permutation [4,0,1,2,3,5] is applied, moving the card at position 4 to the front and shifting others right. This action always rearranges the queue by rotating the fourth card to the first position, regardless of the color of the cards, as the effect is determined by the fixed permutation rule.

## Q03-009

When the action is K2, the queue is rotated right by one position, moving the last card to the front and shifting others to the right. This is determined by the permutation [5,0,1,2,3,4], which consistently reorders the queue by rotating the last element to the first position across all observed transitions.
