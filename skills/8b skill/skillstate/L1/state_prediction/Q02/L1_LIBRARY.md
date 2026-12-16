# L1 Skill Library

## Q02-001

When K3 is pressed, apply the permutation [0,1,2,4,5,3], which rotates the last three positions (indices 3-5) to the right by one. This rule applies regardless of the positions of the red cards, as all observed transitions follow this exact permutation.

## Q02-002

When both blue cards are in the right half (positions 3-5), pressing K1 rearranges the queue using the permutation [0,1,3,4,5,2], swapping positions 2↔5 and shifting the right half leftward. Other cases are left unspecified.

## Q02-003

When the two green cards are split (one in the first three positions and one in the last three positions), pressing K2 swaps the cards at positions 2 and 5. Otherwise, the queue remains unchanged.

## Q02-004

When the action is K2 and both green cards are in positions 0-2 (first three positions), the next state is obtained by applying the permutation [0,2,3,4,5,1], which moves the element at position 1 to position 5 while preserving the order of other elements. This rule applies unconditionally under the shared condition of both green cards being in the first three positions.

## Q02-005

When both Blue cards are in the left half (positions 0-2), the action K1 swaps the cards at positions 1 and 4. This rule applies consistently across all observed transitions where the Blue cards are in the left half, resulting in the permutation [0,4,2,3,1,5].

## Q02-006

When the action is K3 and both red cards are in the first three positions, the next state is formed by permuting the first three elements as [2,0,1], leaving the rest unchanged.

## Q02-007

When the two blue cards are split (one in each half), the action K1 rearranges the queue by moving the element at index 3 to the front, shifting the first three elements to the right, and leaving the last two unchanged. The permutation applied is [3,0,1,2,4,5].

## Q02-008

When the action is K3 and both red cards are in the right half (positions 4-6), the next state is obtained by swapping the first and fourth cards (indices 0 and 3) while keeping other positions unchanged. This permutation [3,1,2,0,4,5] applies exclusively under this condition.

## Q02-009

When the action is K2, apply the permutation [4,0,1,2,3,5] to the queue regardless of the before state, as all observed transitions follow this fixed rearrangement rule.
