# L1 Skill Library

## Q07-001

When the action is K3 and both G cards are in the right half (positions 3-5), the permutation [0,1,2,4,5,3] is applied, rotating the last three elements right by one. This condition ensures the rearrangement rule is triggered based on the inspected color's position.

## Q07-002

When the two blue cards are split (one in left half, one in right), pressing K1 swaps positions 2 and 5.

## Q07-003

When the action is K3, the next_state is obtained by swapping the elements at positions 2 and 5 (zero-based) of the before state, regardless of their colors or positions, following a fixed permutation [0,1,5,3,4,2].

## Q07-004

When the action is K2 and both R cards are in the right half (positions 3-5), the next state is obtained by applying the permutation [0,2,3,4,5,1] to the before state.

## Q07-005

When the action K1 is pressed, if both blue cards are in the right half (positions 4-6), swap positions 1 and 3. Otherwise, leave the queue unchanged.

## Q07-006

When the green cards are both in the first three positions (BOTH_LEFT), pressing K3 applies a left rotation, moving the last element to the front and shifting others left. The next state is computed by this permutation: [1,2,3,4,5,0].

## Q07-007

When the action is K1 and both blue cards are in the first three positions (BOTH_LEFT), the next state is computed by applying the permutation [3,0,1,2,4,5].

## Q07-008

When the action is K2, the next_state is the permutation of the before state with the permutation [4,0,1,2,3,5].

## Q07-009

When the action is K2 and both R cards are in the left half (positions 0-2), the next state is obtained by swapping the cards at positions 0 and 4, leaving the rest unchanged.
