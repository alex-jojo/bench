# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation (evidence: Q12-002, Q12-008)
- When BOTH_RIGHT, permutation (evidence: Q12-002, Q12-008)
- When SPLIT, permutation (evidence: Q12-002, Q12-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K1 exist across different branches. The permutation [0,1,3,4,5,2] (Q12-002) and [4,0,1,2,3,5] (Q12-008) both apply to the same action but produce different next states for overlapping input states. The swap rule (Q12-004) is inconsistent with the other two in scenarios where blue cards are not in specific positions. No single rule satisfies all observed transitions without conflict.

## Action "K2"

- When When the action is K2, the next state is determined by permuting the queue positions [0,1,5,3,4,2], swapping the cards at positions 2 and 5 while keeping others unchanged., permutation (evidence: Q12-003)
- When When the action is K2, the queue is rotated left by one position, moving the first element to the end., permutation (evidence: Q12-005)
- When When action K2 is performed, the card at index 3 (fourth position) is moved to the front, followed by the remaining cards in their original order (indices 0, 1, 2, 4, 5)., permutation (evidence: Q12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for K2 action: [0,1,5,3,4,2], [1,2,3,4,5,0], and [3,0,1,2,4,5] are all valid based on observed transitions, but the same action must use a single rule. The evidence does not resolve this conflict, leading to uncertainty in the correct rearrangement rule.

## Action "K3"

- When right_half_has_red, rotate_right_half_left_by_one (evidence: Q12-001)
- When both_red_in_first_half, swap_first_two_red_with_third_position (evidence: Q12-006)
- When general_case, swap_first_last_elements (evidence: Q12-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist for K3 when both red cards are in the first half and the right half contains a red card. The conditions for Q12-006 and Q12-001 are not mutually exclusive, leading to potential conflicts in state transitions.
