# L1 Skill Library

## Q03-001

When both blue cards are in the left half (positions 1-3), pressing K3 swaps positions 3 and 5. Otherwise, the rule is unspecified.

## Q03-002

When the action is K1 and both Green cards are in the right half (positions 3-5), the next state is obtained by permuting the queue as [0,2,3,4,5,1].

## Q03-003

When the action is K3, the next state is obtained by swapping the cards at positions 2 and 4 regardless of the blue cards' positions.

## Q03-004

When the red cards are both in the right half (positions 4-6), the action K2 swaps the second and sixth elements of the queue, applying the permutation [0,5,2,3,4,1].

## Q03-005

When the action is K3 and the two blue cards are split (one in positions 1-3 and the other in 4-6), the next_state is computed by shifting all cards left by one position and moving the first card to the end, represented by the permutation [1,2,3,4,5,0].

## Q03-006

When the action is K2, the next state is obtained by applying the permutation [0,5,2,3,4,1] if both R cards are in positions 4-6 (BOTH_RIGHT), and the permutation [2,0,1,3,4,5] otherwise. This rule separates the counterexamples from the positive examples by aligning with the observed rearrangement patterns based on R card positions.

## Q03-007

When the action K1 is performed, the first three cards in the queue are reversed, and the remaining cards remain unchanged.

## Q03-008

When the action is K1 and both Green cards are in the left half (positions 0-2), the next state is obtained by permuting the queue with the permutation [4,0,1,2,3,5].

## Q03-009

When the action is K2 and both R cards are in positions 1 through 3 (BOTH_LEFT), the next state is formed by moving the last element to the front, shifting all others right by one. This left rotation applies consistently for K2 in this condition.
