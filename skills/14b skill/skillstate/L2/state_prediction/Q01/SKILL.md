# One-Step State Transitions

## Action "K1"

- When BOTH_RIGHT, permutation [0,1,2,4,5,3] (left rotation of right half) (evidence: Q01-003)
- When SPLIT, permutation [3,0,1,2,4,5] (move position 3 to front, shift first three right) (evidence: Q01-018)
- When BOTH_LEFT, unresolved (conflicting permutations observed in Q01-015, Q01-017) (evidence: Q01-015, Q01-017)

The effect is unknown when no single branch applies.

### Unresolved

- BOTH_LEFT

## Action "K2"

- When BOTH_LEFT, move the second blue card (higher index) to the end (evidence: Q01-007, Q01-011)
- When BOTH_RIGHT, move the leftmost blue card (lower index) to the front (evidence: Q01-019)
- When SPLIT, swap the two blue cards (evidence: Q01-006, Q01-008, Q01-009, Q01-012, Q01-013, Q01-014, Q01-021, Q01-023)

The effect is unknown when no single branch applies.

### Unresolved

- The SPLIT branch involves swapping blue cards, but observed permutations vary depending on their exact positions (e.g., [0,1,4,3,2,5] vs [0,5,2,3,4,1]). This suggests the rule is operation-based (swap) rather than a fixed permutation, which cannot be fully captured in the schema without knowing the card indices beforehand.

## Action "K3"

- When BOTH_LEFT, permutation (evidence: Q01-016)
- When BOTH_RIGHT, permutation (evidence: Q01-001, Q01-002, Q01-005)
- When SPLIT, permutation (evidence: Q01-001, Q01-004)

The effect is unknown when no single branch applies.

### Unresolved

- The permutation for the BOTH_RIGHT case is ambiguous as different transitions show swapping positions 3-4, 4-5, or 3-5. The rule specifies swapping the two green cards in the right half, but the exact permutation depends on their positions, leading to uncertainty in the exact transformation.
