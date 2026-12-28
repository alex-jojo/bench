# L1 Skill Library

## Q07-001

When K3 is pressed and both green cards are in positions 3, 4, or 5, the permutation [0,1,2,4,5,3] is applied, cycling the cards in positions 3, 4, and 5. This swaps the green cards and the card in position 5 (or 3, depending on their original placement) to achieve the observed effect.

## Q07-002

When the two blue cards are split, swap their positions in the queue. If both are in the left half, keep them in the left; if both are in the right half, keep them in the right.

## Q07-003

When the action is K3, the third and sixth positions in the queue are swapped regardless of the positions of the green cards, as all observed transitions show a consistent permutation of [0,1,5,3,4,2].

## Q07-004

When K2 is pressed, the permutation [0,2,3,4,5,1] is applied to the current state, swapping the card at position 1 with the card at position 2 and moving the card at position 1 to the end. This rule is triggered by the action K2 regardless of the positions of red cards, as the observed effect consistently applies this permutation across all transitions.

## Q07-005

When the action is K1, swap the cards in positions 1 and 3 of the queue, leaving all other positions unchanged.

## Q07-006

When action K3 is performed, the queue is rotated right by one position, moving the last element to the front and shifting all others right. This applies regardless of the color positions, as the key's color (green) determines the target but the rearrangement is a fixed rotation.

## Q07-007

When both blue cards are in the first half (positions 0-2), the first blue card moves to position 1, the second to position 3, and the green card at position 3 moves to position 0. This is inferred from transitions where blue cards are in the first half, and the permutation swaps the green card in position 3 with the first blue card while moving the second blue card to position 3.

## Q07-008

When the action is K2, the queue is rearranged by moving the card at position 4 to the front and shifting all other cards to the right by one, with the last card remaining unchanged. This results in the permutation [4,0,1,2,3,5].

## Q07-009

When the two red cards are in the first half (positions 0-2 in zero-based indexing), the action K2 swaps the card at position 0 with the card at position 4, leaving other positions unchanged. This results in the permutation [4,1,2,3,0,5].
