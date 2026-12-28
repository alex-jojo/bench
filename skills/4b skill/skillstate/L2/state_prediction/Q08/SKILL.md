# One-Step State Transitions

## Action "K1"

- When When both green cards are in the left half (positions 0-2), move the second green card to position 5, preserving the first green's position (evidence: Q08-001)
- When When the action is K1, swap positions 0 and 3, swap positions 0 and 3 of the before state (evidence: Q08-007)
- When When the action is K1, move the card at index 4 to the front, move the card at index 4 to the front, followed by the remaining cards in their original order (evidence: Q08-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K1 action: Q08-001, Q08-007, and Q08-008 describe mutually exclusive permutations. The observed transitions in each bucket demonstrate distinct effects, indicating no single rule applies universally. The same key and case must use the same rearrangement rule, but the training data contains contradictory outcomes for K1.
- The rule derived from Q08-001 is conditional on green card positions, while Q08-007 and Q08-008 describe general permutations. These rules cannot coexist, and no single rule is consistently validated across all transitions.

## Action "K2"

- When the two red cards are both in the first half (positions 1-3), permutation [3,0,1,2,4,5] (evidence: Q08-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 exist between Q08-002 (swap third/fifth based on color) and Q08-003 (swap second/sixth always). Training data shows both rules applied in different transitions, but the same key and case must use a single rule. No single rule aligns with all observed transitions without contradiction.

## Action "K3"

- When both blue cards are in the left half (positions 1-3) or split, rotate the first three elements left by one position (evidence: Q08-005)
- When both blue cards are in the right half (positions 4-6), rotate the last three elements left by one position (evidence: Q08-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between Q08-005 and Q08-009 for K3 when blue cards are in split positions. The Q08-009 bucket claims the entire queue is rotated left by one, while Q08-005 specifies a rotation of the first three elements when split. This discrepancy suggests the rule depends on the position of the blue cards, but the exact trigger for the split case remains ambiguous.
