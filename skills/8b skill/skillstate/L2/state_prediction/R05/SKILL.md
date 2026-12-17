# One-Step State Transitions

## Action "K1"

- When AB not in before and A and B are disconnected, add AB (evidence: R05-001)
- When AB in before, add DE (evidence: R05-005)
- When AC in before, remove AC (evidence: R05-006)

The effect is unknown when no single branch applies.

### Unresolved

- The rule assumes AB's presence or absence and connectivity between A and B can be determined from the before state, but the exact method to assess connectivity (e.g., via BFS/DFS) is not specified in the training data.

## Action "K2"

- When CD is present in before state, remove CD (evidence: R05-009)
- When CD is not present in before state, add BC (evidence: R05-002)

The effect is unknown when no single branch applies.

### Unresolved

- The rule does not account for cases where other tracks (e.g., AE) are modified in transitions associated with K2. These effects may require additional rules or contextual dependencies not captured by the inspection pair alone.

## Action "K3"

- When BE not in before, add BE (evidence: R05-003)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for K3 toggling BE is supported by R05-003, but no transitions show BE removal. The skill's full description includes both add and remove, but the evidence only confirms adding BE when absent.
