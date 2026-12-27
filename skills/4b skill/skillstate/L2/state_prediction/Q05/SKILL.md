# One-Step State Transitions

## Action "K1"

- When both blue cards are in the left half (positions 0-2), swap positions 2 and 4 (evidence: Q05-001)
- When blue cards are split (one in each half), rotate left by one position (evidence: Q05-005)
- When both blue cards are in the second half (positions 3-5), move first blue card to position 0 (evidence: Q05-006)

The effect is unknown when no single branch applies.

## Action "K2"

- When both red cards are in the first half (positions 1-3), move the last card to the front (evidence: Q05-009)
- When both red cards are in the second half (positions 4-6), swap positions 2 and 5 (evidence: Q05-003)
- When red cards are split (one in each half), swap positions 1 and 4 (evidence: Q05-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 when red cards are split (Q05-003 and Q05-004) require further validation against training data.
- The Q05-009 rule's condition (both red cards in first half) is not explicitly defined in the training data's 'when' clause, leading to ambiguity.

## Action "K3"

- When color is G and both G cards are in the same half (BOTH_LEFT or BOTH_RIGHT), permutation [0,2,3,4,5,1] (evidence: Q05-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 when cards are split (SPLIT): Q05-007 and Q05-008 suggest different permutations [3,1,2,0,4,5] and [4,0,1,2,3,5]. No observed transition definitively resolves this conflict, and the evidence cannot distinguish between the two rules for SPLIT.
