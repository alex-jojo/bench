# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation (evidence: Q03-008)
- When BOTH_RIGHT, permutation (evidence: Q03-002)
- When SPLIT, permutation (evidence: Q03-007)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for SPLIT case (Q03-007) is not explicitly tied to the position of Green cards in the bucket description. The skill description lacks explicit conditions, relying on observed transitions to infer the split case.

## Action "K2"

- When both red cards are in positions 4-6 (BOTH_RIGHT), permutation [0,5,2,3,4,1] (evidence: Q03-004)
- When both red cards are in positions 1-3 (BOTH_LEFT), permutation [5,0,1,2,3,4] (evidence: Q03-009)
- When one red card in positions 1-3 and one in 4-6 (SPLIT), permutation [2,0,1,3,4,5] (evidence: Q03-006)

The effect is unknown when no single branch applies.

## Action "K3"

- When both blue cards in left half (positions 1-3), swap positions 3 and 5 (evidence: Q03-001)
- When both blue cards in right half (positions 4-6), swap positions 2 and 4 (evidence: Q03-003)
- When blue cards split (one in left, one in right), shift all cards left by one and move first to end (evidence: Q03-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 observed in different states. The permutation [0,1,4,3,2,5] (swap 3 and 5) applies when both blue cards are in the left half. The permutation [0,3,2,1,4,5] (swap 2 and 4) applies in other cases. The permutation [1,2,3,4,5,0] (left shift) applies when blue cards are split. No single rule consistently explains all transitions without ambiguity.
