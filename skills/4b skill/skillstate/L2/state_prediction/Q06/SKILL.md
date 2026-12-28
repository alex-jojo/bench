# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation (evidence: Q06-003)
- When SPLIT, permutation (evidence: Q06-002)
- When BOTH_RIGHT, permutation (evidence: Q06-002)
- When OTHER, permutation (evidence: Q06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for BOTH_LEFT and OTHER cases when green cards are in first three positions. The Q06-003 rule (BOTH_LEFT) and Q06-006 rule (OTHER) produce different permutations, but the Q06-003 condition is explicitly defined for BOTH_LEFT cases. The Q06-006 rule applies regardless of green positions, leading to ambiguity in overlapping scenarios.

## Action "K2"

- When both blue cards are in positions 0-2, permutation [3,0,1,2,4,5] (evidence: Q06-007)
- When leftmost blue is in 0-2 and rightmost blue is in 3-5, permutation [1,2,3,4,5,0] (evidence: Q06-005)
- When leftmost blue is in 3-5 and rightmost blue is in 3-5, permutation [1,2,3,4,5,0] (evidence: Q06-005)
- When both blue cards are in positions 1-3, permutation [0,5,2,3,4,1] (evidence: Q06-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting conditions between Q06-005 and Q06-007 rules when both blue cards are in the first half (positions 0-2). The Q06-007 rule specifies a left rotation of the first four elements, while Q06-005 predicts a full left rotation of the entire queue. The observed transitions in Q06-007 support the specific permutation [3,0,1,2,4,5], which contradicts the general left rotation in Q06-005. This ambiguity remains unresolved due to conflicting evidence in the training data.

## Action "K3"

- When both red cards are in the first half (positions 0-2), swap position 0 with 4, leaving other positions unchanged (evidence: Q06-008)
- When both red cards are in the second half (positions 3-5), cycle positions 3, 4, and 5: 3→5, 4→3, 5→4 (evidence: Q06-001)
- When red cards are split between halves, rotate the entire queue (last card moves to front) (evidence: Q06-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 apply to different branches based on red card positions. The observed results for the same before state differ between buckets, indicating multiple valid rules depending on the case.
