# One-Step State Transitions

## Action "K1"

- When both green cards in positions 1-3 (BOTH_LEFT), apply permutation [0,1,3,4,5,2] (evidence: Q08-001)
- When green cards split (one in each half) (SPLIT), apply permutation [3,1,2,0,4,5] (evidence: Q08-007)
- When both green cards in positions 4-6 (BOTH_RIGHT), apply permutation [4,0,1,2,3,5] (evidence: Q08-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations for different cases (BOTH_LEFT, SPLIT, BOTH_RIGHT) cannot be merged into a single rule. The rule must be conditional on the specific case, which is not supported by the JSON schema requiring a single permutation.

## Action "K2"

- When the two red cards are split (one in the first three positions and one in the last three positions), permutation (evidence: Q08-003)
- When the two red cards are both in positions 4 through 6 (BOTH_RIGHT), permutation (evidence: Q08-002)
- When the two red cards are both in positions 1 through 3 (BOTH_LEFT), permutation (evidence: Q08-002)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for K2 when the two red cards are both in positions 1 through 3 (BOTH_LEFT) and when they are both in positions 4 through 6 (BOTH_RIGHT) may be conflated with the unconditional rule in bucket Q08-006, which applies to all cases. Further analysis is needed to resolve this ambiguity.

## Action "K3"

- When both blue cards in positions 0-2, swap positions 1 and 5 (indices 1 and 5) (evidence: Q08-004)
- When both blue cards in positions 4-6, rotate first three elements using permutation [2,0,1,3,4,5] (evidence: Q08-005)
- When blue cards split or other configurations, left rotation by one position using permutation [5,0,1,2,3,4] (evidence: Q08-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 observed in different branches. The left rotation rule (Q08-009) applies to all cases, but specific cases (Q08-004, Q08-005) show different permutations. The recorded results (transitions) take precedence over L1 claims, but the evidence cannot resolve the conflict between the three rules.
