# One-Step State Transitions

## Action "K1"

- When both blue cards are in positions 1-3, permutation [3,0,1,2,4,5] (evidence: Q07-007)
- When both blue cards are in positions 4-6, permutation [0,3,2,1,4,5] (evidence: Q07-005)
- When blue cards are split (one in 1-3, one in 4-6), permutation [0,1,3,4,5,2] (evidence: Q07-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations observed for split cases between Q07-002 (swap 2 and 5) and Q07-005 (swap 1 and 3).
- Q07-005's rule appears inconsistent with cross_feedback cases where changes occur despite non-right-half blue card positions.

## Action "K2"

- When both R cards are in positions 4-6 (right half), permutation [0,2,3,4,5,1] (evidence: Q07-004)

The effect is unknown when no single branch applies.

## Action "K3"

- When both G cards are in the right half (positions 4-6), permutation [0,1,2,4,5,3] (evidence: Q07-001)
- When both G cards are in the first three positions (positions 1-3), permutation [1,2,3,4,5,0] (evidence: Q07-006)
- When one G card in each half (split), permutation [0,1,5,3,4,2] (evidence: Q07-003)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for when the G cards are split (SPLIT) is applied by the permutation [0,1,5,3,4,2], but this rule is not explicitly conditioned on the split state in the training data. The observed transitions in Q07-003 include cases where the G cards are split, but the skill description does not explicitly state this condition. This ambiguity remains unresolved.
