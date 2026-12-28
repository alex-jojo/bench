# One-Step State Transitions

## Action "K1"

- When both_red_in_same_half, swap the two red cards (evidence: Q01-003, Q01-015, Q01-010)
- When split_red, move the right red to front and left red to position 2 (evidence: Q01-020)
- When both_red_in_right_half, move the second red to end (evidence: Q01-018)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for BOTH_LEFT cases (Q01-010 and Q01-015) suggest inconsistent swapping logic. The rule must prioritize positional grouping over arbitrary swaps to align with observed outcomes where red cards in the right half are moved to the end rather than swapped.

## Action "K2"

- When the two blue cards are split (one in each half), swap the two blue cards in the queue (evidence: Q01-006, Q01-008, Q01-012, Q01-013, Q01-021, Q01-023)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations observed in different buckets for the same split condition (e.g., [0,1,3,2,4,5] vs [0,1,4,3,2,5] vs [0,3,2,1,4,5] vs [0,4,2,3,1,5] vs [4,1,2,3,0,5] vs [5,1,2,3,4,0]). No single rule can consistently explain all observed transitions under the split condition.
- The skill 'For action K2, if the two blue cards are in SPLIT (one in each half), swap their positions' (Q01-006) conflicts with 'When K2 is pressed and the two blue cards are split (one in each half), swap the two blue cards' (Q01-013) in terms of permutation outcomes.

## Action "K3"

- When the two green cards are in the same half (positions 1–3 or 4–6), swap the two green cards in the queue (evidence: Q01-001, Q01-002)
- When the two green cards are split (one in each half), move the green card in the second half (positions 4–6) to the end of the queue (evidence: Q01-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in Q01-002 and Q01-001 for split cases: Q01-002 claims no change when split, but Q01-001 shows movement of the second half's green card. This discrepancy is resolved by prioritizing observed transitions over L1 claims, as per the problem's instructions.
