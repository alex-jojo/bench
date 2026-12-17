# One-Step State Transitions

## Action "K1"

- When both red cards in positions 1-3, rotate last three elements left once (evidence: Q04-001)
- When split red cards (one in 1-3, one in 4-6), apply permutation [0,1,3,4,5,2] (evidence: Q04-003)
- When both red cards in positions 4-6, swap first and last elements (evidence: Q04-009)

The effect is unknown when no single branch applies.

### Unresolved

- Bucket Q04-009's rule may apply incorrectly when red cards are not both in the second half (counterexample exists)

## Action "K2"

- When both green cards in left half (positions 1-3), swap positions 1 and 3 (indices 1 and 3) (evidence: Q04-006)
- When green cards split (one in left, one in right), apply permutation [0,1,3,4,5,2] (evidence: Q04-008)
- When both green cards in right half (positions 4-6), apply permutation [5,0,1,2,3,4] (evidence: Q04-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations exist for different green card positions. The rule depends on the position of green cards, which introduces conditional logic. A single permutation cannot fully capture all observed transitions without ambiguity. The most consistent pattern is a rotation of positions 2-5 (indices 2-5) left by one, but this may not apply universally. Further training data is needed to resolve these ambiguities.

## Action "K3"

- When both_blue_cards_are_split, swap positions 3 and 5 (evidence: Q04-002)
- When both_blue_cards_are_in_left_half, apply permutation [2,0,1,3,4,5] (evidence: Q04-007)
- When otherwise, apply permutation [0,2,3,4,5,1] (evidence: Q04-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3: Q04-002 (split) and Q04-005 (unconditional) both apply to different states. The observed transitions in Q04-005 show consistent application of permutation [0,2,3,4,5,1] across all cases, including split Blue cards. However, Q04-002's rule conflicts with this when Blue cards are split. The training data does not provide sufficient evidence to definitively resolve this conflict, as the permutations in Q04-002 and Q04-005 produce different results for the same input state.
