# One-Step State Transitions

## Action "K1"

- When both red cards are split (one in each half), permutation [0,1,3,4,5,2] (evidence: Q04-003)
- When both red cards are in positions 4–6 (BOTH_RIGHT), permutation [5,1,2,3,4,0] (evidence: Q04-009)
- When otherwise, permutation [0,1,2,4,5,3] (evidence: Q04-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K1 when both red cards are in the right half: Q04-001 (swap) and Q04-009 (rotation). Observed transitions in Q04-009 show rotation applies when both red cards are in the right half, so Q04-009 takes precedence.

## Action "K2"

- When action is K2, permutation (evidence: Q04-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between Q04-004 and Q04-006: Q04-004 claims split green cards are swapped only when third and sixth positions are swapped, while Q04-006 states green cards are always swapped regardless of positions. Observed transitions in Q04-006 align with all cases, including cross-feedback scenarios, making it the correct rule.

## Action "K3"

- When both blue cards are in the left half (positions 0-2), permutation [2,0,1,3,4,5] (evidence: Q04-007)
- When both blue cards are in the right half (positions 3-5), permutation [0,2,3,4,5,1] (evidence: Q04-005)
- When blue cards are split (one in each half), permutation [0,1,2,5,4,3] (evidence: Q04-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for split conditions between Q04-002 and Q04-005: [0,1,2,5,4,3] vs [0,2,3,4,5,1]. Training data shows both are applied in different contexts, but no single rule can reconcile them without ambiguity.
