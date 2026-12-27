# One-Step State Transitions

## Action "K1"

- When both blue cards in first half (positions 0-2), permutation [0,4,2,3,1,5] (evidence: Q02-005)
- When both blue cards in second half (positions 3-5), permutation [0,1,3,4,5,2] (evidence: Q02-002)
- When blue cards split (one in each half), permutation [3,0,1,2,4,5] (evidence: Q02-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for 'both blue cards in first half' (Q02-002 and Q02-005) are resolved by aligning with observed transitions where Q02-005's permutation applies when blue cards are in the first half, and Q02-002's permutation applies when blue cards are in the second half.

## Action "K2"

- When always, permutation (evidence: Q02-003, Q02-009, Q02-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 exist: Q02-003 (swap positions 2 and 5) vs Q02-004 (conditional on green card positions) vs Q02-009 (permutation [4,0,1,2,3,5]). The observed transitions in Q02-003 are consistent across all cases, but Q02-004 and Q02-009 show different effects. The correct rule must be derived from the training triples, but no single rule matches all transitions without conflict.

## Action "K3"

- When action is K3, permute by swapping positions 3 and 5 (zero-based) (evidence: Q02-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (Q02-008 and Q02-001) suggest different permutations for K3. The observed data in Q02-001 consistently shows a swap between positions 3 and 5, while Q02-008 describes a swap between positions 0 and 3. These rules are incompatible and cannot both be true for the same action. The evidence in Q02-001 is more universally applicable across all transitions, but the presence of Q02-008 introduces ambiguity. The conditional rule in Q02-006 (based on first three elements matching 'R') is also inconsistent with the other rules and cannot be resolved without further data.
