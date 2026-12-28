# One-Step State Transitions

## Action "K1"

- When both blue cards are in the first half (positions 0-2), swap the two blue cards within the first half (evidence: Q07-005)
- When both blue cards are in the second half (positions 3-5), swap the two blue cards within the second half (evidence: Q07-005)
- When one blue card in first half and one in second half (split), move the left blue card to position 1 and the right blue card to position 3 (evidence: Q07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in Q07-002 and Q07-007 suggests the rule may not fully capture all cases when blue cards are in the same half but cross-halves.
- The exact mechanism for swapping green cards in Q07-007 remains unclear and may not apply to K1 action.

## Action "K2"

- When the two red cards are in positions 1–3 and 4–6 (SPLIT), permutation [4,0,1,2,3,5] (evidence: Q07-008)
- When the two red cards are in positions 0–2 (BOTH_LEFT), permutation [4,1,2,3,0,5] (evidence: Q07-009)
- When the two red cards are in any positions, permutation [0,2,3,4,5,1] (evidence: Q07-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations [0,2,3,4,5,1], [4,0,1,2,3,5], [4,1,2,3,0,5] for K2 are observed under different conditions (SPLIT, BOTH_LEFT, and general). The rule depends on the positions of red cards, but the training data does not explicitly resolve which condition applies in the absence of specific state information.
- Bucket Q07-008's skill incorrectly describes the permutation as [5,0,1,2,3,4], but the actual effect is [4,0,1,2,3,5]. This discrepancy introduces uncertainty in the skill's description.

## Action "K3"

- When both green cards are in positions 1–3 (BOTH_LEFT), permutation [0,1,5,3,4,2] (evidence: Q07-003)
- When green cards are split (one in 1–3, one in 4–6), permutation [0,1,5,3,4,2] (evidence: Q07-003)
- When both green cards are in positions 4–6 (BOTH_RIGHT), permutation [1,2,3,4,5,0] (evidence: Q07-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting permutations [0,1,5,3,4,2] and [1,2,3,4,5,0] apply to different green card positions, but the same action (K3) is described in multiple buckets with varying rules. The training data includes cases where both permutations are observed, indicating that the rule depends on the green card positions. No single rule can resolve all cases without conflicting with the training evidence.
