# One-Step State Transitions

## Action "K1"

- When both red cards in positions 0 and 1, swap positions 0 and 1 (evidence: Q01-015)
- When both red cards in positions 1 and 2, swap positions 1 and 2 (evidence: Q01-010)
- When both red cards in positions 0 and 2, swap positions 0 and 2 (evidence: Q01-017)
- When split red cards (one in left, one in right), swap positions 0 and 3 (evidence: Q01-018)
- When both red cards in positions 3 and 4, swap positions 3 and 4 (evidence: Q01-003)
- When both red cards in positions 4 and 5, swap positions 4 and 5 (evidence: Q01-020)
- When no red cards or other cases, no change (evidence: Q01-022)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for red card positions 0 and 2 (Q01-017 vs Q01-022)
- Ambiguity in split cases (Q01-018 vs Q01-020)
- Inconsistent permutations for same position pairs (Q01-010 vs Q01-015)

## Action "K2"

- When the two blue cards are in split positions (one in the left half and one in the right half), swap the two blue cards (evidence: Q01-007, Q01-008, Q01-013, Q01-014, Q01-021, Q01-023)
- When both blue cards are in the same half, move the rightmost blue card to the end of the queue (evidence: Q01-008, Q01-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist for when the two blue cards are in the same half. Some buckets suggest moving the rightmost blue card to the end, while others imply no action. The observed transitions do not conclusively resolve this ambiguity.

## Action "K3"

- When both green cards are in the same half (positions 0-2 or 3-5), swap the two green cards (evidence: Q01-005)
- When one green card in the left half and one in the right half, move the right green card to the end of the second half (evidence: Q01-005)
- When no green cards in the queue, leave the queue unchanged (evidence: Q01-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact behavior for split cases (one green in each half) is not fully captured in the provided transitions, leading to ambiguity in the precise permutation applied.
