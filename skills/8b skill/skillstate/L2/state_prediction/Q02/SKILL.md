# One-Step State Transitions

## Action "K1"

- When both blue cards in left half (positions 0-2), permutation [0,4,2,3,1,5] (evidence: Q02-005)
- When both blue cards in right half (positions 3-5), permutation [0,1,3,4,5,2] (evidence: Q02-002)
- When split (one blue card in each half), permutation [3,0,1,2,4,5] (evidence: Q02-007)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for non-split cases (left/right) is verified, but the split case has counterexamples that are invalid due to mismatched conditions. The exact behavior for unobserved cases remains uncertain.

## Action "K2"

- When both green cards are split (one in positions 0-2 and one in 3-5), permutation [0,1,5,3,4,2] (evidence: Q02-003)
- When both green cards are in positions 0-2, permutation [0,2,3,4,5,1] (evidence: Q02-004)
- When both green cards are in positions 3-5, permutation [4,0,1,2,3,5] (evidence: Q02-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations observed in different states: [0,1,5,3,4,2], [0,2,3,4,5,1], and [4,0,1,2,3,5] apply to distinct conditions. The training data lacks a unified rule that consistently explains all transitions without conditional branching.

## Action "K3"

- When both red cards are in positions 1-3, permutation [2,0,1,3,4,5] (evidence: Q02-006)
- When both red cards are in positions 4-6, permutation [3,1,2,0,4,5] (evidence: Q02-008)
- When other cases, permutation [0,1,2,4,5,3] (evidence: Q02-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 based on red card positions. The general rule [0,1,2,4,5,3] (Q02-001) may not apply when red cards are in first three (Q02-006) or right half (Q02-008) positions. Specific conditions require distinct permutations.
