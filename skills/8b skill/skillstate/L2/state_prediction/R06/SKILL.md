# One-Step State Transitions

## Action "K1"

- When AB not in before, add AB (evidence: R06-001)
- When AB in before, remove AE (evidence: R06-008)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for K1 involves modifying tracks outside the inspection pair AB (AE), which may indicate an interaction between tracks not directly related to the inspection pair. This ambiguity is unresolved and may require further training data.

## Action "K2"

- When AC is present in before_state, remove AC (evidence: R06-006)
- When any track connected to C or D is missing in before_state, add a track connected to C or D (evidence: R06-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact track added when connected to C or D is not deterministic and depends on the current state.

## Action "K3"

- When BE not present, add BE (evidence: R06-003, R06-009)

The effect is unknown when no single branch applies.

### Unresolved

- R06-007
