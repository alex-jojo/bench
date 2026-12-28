# One-Step State Transitions

## Action "K1"

- When AB is present in the state, Remove track AB from the state. (evidence: R01-005)
- When AB is not present in the state, Add track AE to the state if it is not already present. (evidence: R01-005)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for K1's effect on CD (R01-008) is unrelated to the AB inspection pair and does not conflict with the K1 action's primary effect on AB. It is considered a separate, unlinked transformation.

## Action "K2"

- When CD is directly connected (track CD exists), remove track AC (evidence: R01-006)
- When CD is disconnected and AD is absent, add track AD (evidence: R01-001)
- When BD or BE are present, add track BC (evidence: R01-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R01-001 and R01-003 when multiple conditions are met simultaneously (e.g., CD is disconnected, AD is absent, and BD/BE are present).

## Action "K3"

- When the inspection pair is BE, toggle the presence of track BE (evidence: R01-004, R01-007)

The effect is unknown when no single branch applies.

### Unresolved

- The effect of K3 on DE (as described in R01-009) is not part of the rule for BE and is considered a separate action or unrelated effect.
