# One-Step State Transitions

## Action "K1"

- When BOTH_LEFT, permutation [0,1,4,3,2,5] (swap indices 2 and 4) (evidence: Q05-001)
- When SPLIT, permutation [1,2,3,4,5,0] (rotate left by 1) (evidence: Q05-005)
- When BOTH_RIGHT, permutation [3,0,1,2,4,5] (move position 3 to front) (evidence: Q05-006)

The effect is unknown when no single branch applies.

### Unresolved

- Q05-001 mentions an uncertain case where the condition is not met, but no alternative rule is defined for that scenario

## Action "K2"

- When BOTH_LEFT, permutation [5, 0, 1, 2, 3, 4] (move last card to front, shift others right) (evidence: Q05-009)
- When SPLIT, permutation [0, 4, 2, 3, 1, 5] (swap positions 1 and 4) (evidence: Q05-004)
- When BOTH_RIGHT, permutation [0, 3, 2, 1, 4, 5] (swap positions 1 and 3) (evidence: Q05-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 when red cards are in BOTH_RIGHT (Q05-003) and SPLIT (Q05-004) positions show different permutations, but the branch determination (BOTH_LEFT/SPLIT/BOTH_RIGHT) is mutually exclusive. No overlap in branch conditions.

## Action "K3"

- When BOTH_LEFT, permutation (evidence: Q05-002)
- When BOTH_RIGHT, permutation (evidence: Q05-007)
- When SPLIT, permutation (evidence: Q05-008)

The effect is unknown when no single branch applies.
