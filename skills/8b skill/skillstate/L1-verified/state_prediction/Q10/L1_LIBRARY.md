# L1 Skill Library

## Q10-001

When both G cards are in the back half (positions 4-6), the next_state is obtained by rotating the back half left by one position. However, this rule is contradicted by multiple counterexamples where G cards are split or in the front half, yet rotation occurs. The skill remains uncertain due to inconsistent application of the rule across cases. Counts: 11 consistent, 18 counterexamples, 1 uncertain. Action: K1. Condition: both G in back half. Update: rotate back half left. Uncertainty persists due to conflicting evidence in cross_feedback examples.

## Q10-002

The action K2 applies the permutation [0,1,4,3,2,5] to the before state, swapping positions 2 and 4 regardless of the card colors or their positions, as all observed effects align with this fixed rearrangement rule.

## Q10-003

When the action is K2, the next_state is obtained by applying the permutation [0,2,3,4,5,1] to the before state, regardless of the positions of the blue cards. This rule consistently transforms the queue by moving the element at index 1 to the end while shifting others left, as observed in all transitions.

## Q10-004

When the action is K3 and both Red cards are in the right half (positions 3-5 in 0-based), apply the permutation [0,5,2,3,4,1] to rearrange the queue. This rule matches all observed transitions where K3 swaps the first and last elements, and shifts the middle elements accordingly, preserving the Red cards' positions within the right half.

## Q10-005

When the action is K3, the next_state is obtained by rotating the entire queue left by one position, moving each card from position i to position (i-1) mod 6, with the first card (position 1) moving to position 6. This permutation [2,3,4,5,6,1] applies unconditionally for K3, as all observed transitions in the in_bucket examples exhibit this exact rearrangement regardless of the card colors or positions. The cross_feedback counterexamples either represent errors in observation or unobserved cases that remain open due to insufficient data to confirm or refute the rule further.

## Q10-006

When the two green cards are split (one in the first three positions and one in the last three positions), the action K1 reverses the first three elements of the queue.

## Q10-007

When K2 is pressed and both blue cards are in the right half (positions 4-6), the next state is obtained by applying the permutation [3,0,1,2,4,5].

## Q10-008

When the R cards are split (one in the left half and one in the right half), applying K3 results in the permutation [4,0,1,2,3,5].

## Q10-009

When the action is K1, the next_state is obtained by applying the permutation [5,0,1,2,3,4] to the before state, shifting the last element to the front and rotating the rest left. This rule applies unconditionally for K1 based on the consistent permutation observed across all transitions.
