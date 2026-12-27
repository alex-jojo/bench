# One-Step State Transitions

## Action "K1"

- When both red cards in first half (positions 1-3), swap third and sixth elements (indices 2 and 5) (evidence: Q09-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K1 when both red cards are in the first half (Q09-002) and when swapping R cards (Q09-007) produce inconsistent permutations. Observed transitions in Q09-002 (swap indices 2 and 5) and Q09-007 (permutation [3,0,1,2,4,5]) are incompatible for the same condition. The correct rule must be derived from the training data, but no single rule satisfies all observed transitions without contradiction.

## Action "K2"

- When B cards are in SPLIT (one in each half), swap positions 0 and 4 (evidence: Q09-009)
- When B cards are not in SPLIT, apply permutation [2,0,1,3,4,5] (evidence: Q09-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between Q09-003 and Q09-006: Q09-003 claims B cards are moved to 5/6, but Q09-006's permutation [2,0,1,3,4,5] does not affect B cards in the first three positions. However, Q09-003's examples show B cards in positions 0 and 1 after the action, contradicting the 'moved to 5/6' claim. This inconsistency is resolved by prioritizing Q09-006's permutation as the general rule, with Q09-009's SPLIT-specific rule as an exception.

## Action "K3"

- When When K3 is pressed, the cards at positions 2 and 5 are swapped in the queue., permutation (evidence: Q09-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist for action K3 (Q09-001, Q09-004, Q09-008). The data does not resolve which permutation is correct, as each bucket's rule is supported by distinct transitions. No single rule is universally valid across all observed cases.
