# One-Step State Transitions

## Action "K1"

- When both green cards are in the same half (positions 1-3 or 4-6), swap the two green cards (evidence: Q03-002, Q03-007)
- When green cards are split (one in each half), move the left green card to the front (position 0), and the right green card to the right half's original position (position 4) (evidence: Q03-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in Q03-002 and Q03-007 for same-half green cards: Q03-002 describes a split case, while Q03-007 describes a same-half case. The observed transitions in Q03-007 (e.g., reversing first three positions) are inconsistent with the permutation in Q03-002. These rules cannot both be valid for the same action and branch.

## Action "K2"

- When When both red cards are in the second half (positions 3-5), swap the cards at positions 1 and 5 (evidence: Q03-004)
- When When the first three elements are rotated left, permutation [2,0,1,3,4,5] (evidence: Q03-006)
- When When the queue is rotated right, permutation [5,0,1,2,3,4] (evidence: Q03-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 action observed in different states: permutation [2,0,1,3,4,5] (Q03-006) and [5,0,1,2,3,4] (Q03-009) are mutually exclusive and cannot both apply. The condition for Q03-004 (red cards in second half) is not explicitly defined in the problem's state, leading to ambiguity in which rule to prioritize.
- The problem states that the same key and case use the same rearrangement rule, but the training data shows three distinct permutations for K2. This inconsistency implies the rules cannot be uniquely determined without additional state-specific constraints.

## Action "K3"

- When when the action is K3, left rotation by one position (evidence: Q03-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 exist in buckets Q03-001 and Q03-003, but Q03-005's consistent left rotation permutation is supported by 10+ transitions across multiple cases.
- The Q03-003 bucket's [0,3,2,1,4,5] rule is contradicted by cross-feedback examples, suggesting it is not universally valid.
- Q03-001's [0,1,4,3,2,5] rule is conditionally applicable only when both B cards are in the left half, which is a specific case not generalizable to all K3 presses.
