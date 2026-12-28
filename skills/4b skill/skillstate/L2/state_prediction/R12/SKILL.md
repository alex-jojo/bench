# One-Step State Transitions

## Action "K1"

- When AB is directly disconnected (no direct track and no indirect path), Add track AB (evidence: R12-001)
- When AB is directly connected (direct track exists), Remove track BE (evidence: R12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in R12-003 suggests AE might be added when AB is disconnected, but this conflicts with R12-001's rule that AB should be added. The problem's constraint that the same button and relationship always select the same edit resolves this conflict in favor of R12-001.

## Action "K2"

- When inspection_pair is CD, toggle the presence of track CD (evidence: R12-008)

The effect is unknown when no single branch applies.

### Unresolved

- The pre-press relationship for the inspection pair CD (direct/indirect/disconnected) cannot be determined without knowledge of the initial state. The rule for K2 depends on the state of CD before the action, but the initial state is not provided in the training data.

## Action "K3"

- When BE is connected, add AD (evidence: R12-002)
- When BE is disconnected, add BD and remove CE (evidence: R12-004, R12-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K3 when BE is disconnected: R12-004 (add BD) and R12-009 (remove CE) are both applicable but may conflict with R12-002 (add AD) in the same state.
