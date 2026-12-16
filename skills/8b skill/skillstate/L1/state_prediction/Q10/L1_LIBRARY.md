# L1 Skill Library

## Q10-001

When both G cards are in the back half (positions 3-5), the next_state is obtained by rotating the back half left by one position (permutation [0,1,2,4,5,3]).

## Q10-002

The action K2 applies the permutation [0,1,4,3,2,5] to the before state, swapping positions 2 and 4 regardless of the card colors or their positions, as all observed effects align with this fixed rearrangement rule.

## Q10-003

When the action is K2, the next_state is obtained by applying the permutation [0,2,3,4,5,1] to the before state, regardless of the positions of the blue cards. This rule consistently transforms the queue by moving the element at index 1 to the end while shifting others left, as observed in all transitions.

## Q10-004

When the action is K3 and both Red cards are in the right half (positions 3-5 in 0-based), apply the permutation [0,5,2,3,4,1] to rearrange the queue. This rule matches all observed transitions where K3 swaps the first and last elements, and shifts the middle elements accordingly, preserving the Red cards' positions within the right half.

## Q10-005

When the action is K3, the next_state is obtained by rotating the entire queue right by one position, moving each card from position i to position (i+1) mod 6, with the last card (position 5) moving to position 0. This permutation [1,2,3,4,5,0] applies unconditionally for K3, as all observed transitions exhibit this exact rearrangement regardless of the card colors or positions.

## Q10-006

When the two green cards are split (one in the first three positions and one in the last three positions), the action K1 reverses the first three elements of the queue.

## Q10-007

When K2 is pressed and both blue cards are in the right half (positions 4-6), the next state is obtained by applying the permutation [3,0,1,2,4,5].

## Q10-008

When the R cards are split (one in the left half and one in the right half), applying K3 results in the permutation [4,0,1,2,3,5].

## Q10-009

When the action is K1, the next_state is obtained by applying the permutation [5,0,1,2,3,4] to the before state, shifting the last element to the front and rotating the rest left. This rule applies unconditionally for K1 based on the consistent permutation observed across all transitions.
