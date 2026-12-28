# One-Step State Transitions

## Action "K1"

- When both green cards are in the left half (positions 0-2), permutation [5,0,1,2,3,4] (evidence: Q10-009)
- When green cards are split (one in each half), permutation [2,1,0,3,4,5] (evidence: Q10-006)
- When both green cards are in the right half (positions 3-5), permutation [0,1,2,4,5,3] (evidence: Q10-001)

The effect is unknown when no single branch applies.

## Action "K2"

- When both blue cards in left half (positions 1-3), swap positions 2 and 4 (evidence: Q10-002)
- When blue cards split (one in each half), move first blue card (from left half) to end (evidence: Q10-003)
- When both blue cards in right half (positions 4-6), swap positions 3 and 0 (evidence: Q10-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 when blue cards are in different positions (BOTH_LEFT, SPLIT, BOTH_RIGHT) are distinct and non-overlapping, so no conflict exists. Each rule applies to its specific condition.

## Action "K3"

- When both R cards in left half (positions 0-2), permutation [1,2,3,4,5,0] (evidence: Q10-005)
- When both R cards in right half (positions 3-5), permutation [0,5,2,3,4,1] (evidence: Q10-004)
- When split (one R in left, one in right), permutation [4,0,1,2,3,5] (evidence: Q10-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for split cases: Q10-004 states 'unspecified' but Q10-008 provides a specific permutation. Observed transitions in Q10-008 demonstrate the permutation applies when R cards are split, overriding the unspecified claim from Q10-004.
