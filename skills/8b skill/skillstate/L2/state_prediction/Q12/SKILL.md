# One-Step State Transitions

## Action "K1"

- When both blue cards in positions 1-3, permutation [0,3,2,1,4,5] (evidence: Q12-004)
- When both blue cards in positions 4-6, permutation [0,1,3,4,5,2] (evidence: Q12-002)
- When split blue cards, permutation [4,0,1,2,3,5] (evidence: Q12-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about the exact rearrangement rule for K1 when blue cards are in the left half (Q12-004) and when split (Q12-008) show inconsistencies. The rule for the left half is contradicted by multiple counterexamples, and the split case has ambiguous application. The skill in Q12-004 is unreliable due to contradictions, and the split case's rule may not cover all scenarios.

## Action "K2"

- When both green cards are in positions 0-2 (BOTH_LEFT), permutation [1,2,3,4,5,0] (evidence: Q12-005)
- When both green cards are in positions 3-5 (BOTH_RIGHT), permutation [0,1,5,3,4,2] (evidence: Q12-003)
- When green cards are split (SPLIT), permutation [3,0,1,2,4,5] (evidence: Q12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 apply under different conditions (BOTH_LEFT, BOTH_RIGHT, SPLIT). The observed transitions in each bucket demonstrate distinct permutations, but no single rule consistently explains all cases. The first bucket's rule (swap positions 3 and 6) is unconditionally applied, but other buckets show conditional behavior based on green card positions. The evidence does not resolve whether these rules are mutually exclusive or if there is an overarching pattern that encompasses all scenarios.

## Action "K3"

- When both red cards are in positions 1-3 (BOTH_LEFT), permutation [2,0,1,3,4,5] (evidence: Q12-006)
- When both red cards are in positions 4-6 (BOTH_RIGHT), permutation [5,1,2,3,4,0] (evidence: Q12-009)
- When otherwise, permutation [0,1,2,4,5,3] (evidence: Q12-001)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for K3 depends on the position of the red cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The same key and case always use the same rearrangement rule, but the exact permutation varies based on the position of the red cards. The general rotation [0,1,2,4,5,3] applies when the red cards are not both in the first three or last three positions. However, specific cases (BOTH_LEFT or BOTH_RIGHT) override this default rule.
