# L1 Skill Library

## Q01-001

When the key is K3 (green), the action swaps the last two elements of the queue, regardless of the positions of the green cards.

## Q01-002

When K3 is pressed, if the two green cards are split (one in the first half and one in the second half), swap them. Otherwise, no change occurs. The swap specifically targets the cards at positions 3 and 4 in the queue, regardless of their original IDs, ensuring the green cards are exchanged when they are in separate halves. This rule is derived from the consistent swapping of elements at indices 3 and 4 across all observed transitions, which aligns with the 'split' condition for green cards (K3's inspected color).

## Q01-003

For K1, if the two red cards are split (one in each half), swap them. Otherwise, no change.

## Q01-004

When the card at position 3 (original index 3) is green (G), the action K3 moves it to the end of the queue. The next state is computed by swapping the card at position 3 with the last position, resulting in a permutation [0,1,2,4,5,3].

## Q01-005

When K3 is pressed, if the two green cards are in positions 4-6 (1-based), swap them. This is determined by checking the original queue's green card indices (3 and 5 in 0-based) and swapping their positions in the next state.

## Q01-006

For action K2, if the two blue cards are in SPLIT (one in each half), swap their positions. The next state is determined by swapping the cards at indices 2 and 3 in the original queue.

## Q01-007

When K2 is pressed, if the card in position 2 is blue, swap it with the card in position 5.

## Q01-008

When K2 is used and the two blue cards are split (one in each half), swap them.

## Q01-009

When K2 is pressed, the two blue cards in the queue are swapped regardless of their positions, resulting in a permutation where their indices are exchanged.

## Q01-010

When K1 is pressed, if both red cards are in the left half (positions 0-2), swap them. The next state is computed by exchanging their positions.

## Q01-011

When K2 is pressed and both blue cards are in the left half (positions 0-2), move the second blue card (position 1) to the end of the queue. This results in the permutation [0,2,3,4,5,1] by swapping the blue card at position 1 with the card at position 5.

## Q01-012

When using K2 (blue) and the two blue cards are in split positions (one in each half of the queue), swap their positions. The next state is computed by exchanging the blue cards at indices 1 and 3.

## Q01-013

When K2 is pressed and the two B cards are split (one in positions 1-3 and one in 4-6), swap the B cards at positions 1 and 4.

## Q01-014

When the two blue cards are in positions 1 and 5, K2 swaps them.

## Q01-015

For action K1, if both red cards are in positions 0-2 (BOTH_LEFT), swap the first two elements. The next state is a permutation where the first two cards are swapped, confirmed by all transitions where red cards are in the left half.

## Q01-016

When K3 is pressed, the queue is shifted left by one, moving the last card to the front. This applies when the action is K3, and the next state is determined by the permutation [1,2,3,4,5,0], which shifts all elements left by one position.

## Q01-017

When both R cards are in the left half (positions 0-2), K1 swaps them, reversing the first three elements and keeping the rest unchanged.

## Q01-018

For action K1, when the two red cards are present, swap their positions in the queue. The next state is determined by exchanging the two red cards' indices in the permutation, regardless of their initial positions.

## Q01-019

When K2 is pressed and both blue cards are in the second half (positions 3-5), the card at position 3 is moved to the front, resulting in the permutation [3,0,1,2,4,5].

## Q01-020

When the two red cards are split (SPLIT), K1 moves the red card from the right half to the front and the other red card to position 1.

## Q01-021

When using K2 (blue) and the two blue cards are split (one in each half), swap their positions.

## Q01-022

When action K1 is performed, if both red cards are present in the queue, the red card at index 5 is moved to the front, shifting all other cards right by one position. This results in a permutation where the red card at index 5 becomes the first element, followed by the remaining cards in their original order.

## Q01-023

When the action is K2, swap the first and last cards in the queue, as the color B (assigned to K2) indicates a swap between the two B cards located at the ends of the queue.
