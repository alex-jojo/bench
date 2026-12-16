# L1 Skill Library

## Q05-001

When the action K1 is performed, the cards at positions 2 and 4 are swapped, regardless of their colors. This rule applies unconditionally based on the observed effect across all transitions, where the permutation consistently swaps these two positions.

## Q05-002

When the action is K3, the next state is obtained by applying the permutation [0,2,3,4,5,1] to the before state, which moves the element at index 1 to the end of the queue.

## Q05-003

When action K2 is performed, the next_state is obtained by swapping the cards at positions 1 and 3 (zero-based indices), which corresponds to the permutation [0,3,2,1,4,5]. This rule applies unconditionally for K2 based on the observed transitions, where all before states resulted in this exact permutation regardless of card identities or positions.

## Q05-004

When the action is K2, swap the elements at positions 1 and 4 in the queue.

## Q05-005

When the action is K1, the next_state is the permutation [1,2,3,4,5,0] applied to the before state.

## Q05-006

For action K1, if both blue cards are in the right half (positions 3-5), apply the permutation [3,0,1,2,4,5] to rearrange the queue. Otherwise, leave the rearrangement unspecified.

## Q05-007

When the action is K3, the next state is obtained by swapping the cards at positions 0 and 3 in the before state, regardless of their colors or positions, resulting in the permutation [3,1,2,0,4,5].

## Q05-008

When the action is K3, the next_state is obtained by applying the permutation [4,0,1,2,3,5] to the before state. This rearrangement swaps the two G cards if they are in split positions, and shifts elements to achieve the specified permutation regardless of their initial positions.

## Q05-009

When the action is K2, the next_state is computed by applying the permutation [5,0,1,2,3,4] to the before state. This rule applies unconditionally for K2, shifting the last card to the front and moving all others left by one position.
