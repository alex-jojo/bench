# One-Step State Transitions

## Action "K1"

- When AB is directly connected, remove track AB (evidence: R11-006)
- When AB is indirectly connected, add track BE (evidence: R11-003)
- When AB is disconnected, no change (evidence: R11-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R11-003 and R11-008 when AB is indirectly connected: R11-003 adds BE, while R11-008 removes CD. The training data shows both effects, but the same button and relationship must select a single edit. This ambiguity cannot be resolved with the provided information.

## Action "K2"

- When the inspection pair CD is disconnected, add the track DE to the next state (evidence: R11-005)
- When the inspection pair CD is connected, add the track CD to the next state (evidence: R11-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact determination of whether CD is connected or disconnected in the before state requires evaluating the graph connectivity, which is not directly specified in the training data. This ambiguity persists in cases where the presence of CD is not explicitly stated but the connectivity state is inferred from other tracks.

## Action "K3"

- When BE is indirect, add AC (evidence: R11-001)
- When BE is disconnected, add AE (evidence: R11-002)
- When BE is connected, remove CE (evidence: R11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist for K3 when BE is connected (R11-009 suggests removal of CE, but other transitions show AC or AE added). The same button and relationship (K3/BE) must select a single edit, but training data shows inconsistent outcomes. This ambiguity cannot be resolved with the given information.
