# L1 Skill Library

## Q09-001

When pressing K3, if the green cards are split (one in the left half and one in the right half), swap the left green card with the card at position 3 and the right green card with the card at position 5. If both green cards are in the left half, move them to the right half by swapping with the two rightmost cards. If both are in the right half, move them to the left half by swapping with the two leftmost cards.

## Q09-002

When the action is K1 and both red cards are in the left half (positions 1-3), the next state is obtained by applying the permutation [0,1,5,3,4,2], swapping the third and sixth elements while leaving others unchanged. This rule is consistent with all positive examples where the condition is met, but fails in cases where the condition is not met (e.g., split or right-half red cards), which are counterexamples. The rule remains valid for its specified condition despite these failures, as the evidence only confirms its correctness when both red cards are in the left half.

## Q09-003

When the action is K2, apply the permutation [0,2,3,4,5,1] to the before state to compute the next state, moving the second blue card to the end while preserving other positions.

## Q09-004

When both green cards are in the right half (positions 4-6), the action K3 swaps positions 1 and 3 (0-based indices), resulting in the permutation [0,3,2,1,4,5].

## Q09-005

When the action is K1, the next state is the permutation [2,3,4,5,6,1] of the before state.

## Q09-006

When the action is K2, the next state rearranges the first three elements as [third, first, second], but this rule is contradicted by cross-feedback cases where elements outside the first three positions are moved into the first three positions. The rule fits the positive examples but is inconsistent in other scenarios, leaving its universal validity uncertain beyond the provided data.

## Q09-007

When K1 is pressed, the next state is obtained by applying the permutation [3,0,1,2,4,5] to the before state, moving the element at index 3 to position 0 and shifting elements 0-2 right by one.

## Q09-008

When the action is K3 and both green cards are in the left half (positions 0-2), apply the permutation [4,0,1,2,3,5] to rearrange the queue. This rule consistently transforms the before state into the next_state by moving the element at position 4 to the front, shifting others left, and leaving the last element unchanged.

## Q09-009

When pressing K2, if the two blue cards are split (one in the first three positions and one in the last three), the next state is obtained by swapping the first and fifth positions (indices 0 and 4) while keeping other positions unchanged.
