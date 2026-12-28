# One-Step State Transitions

## Action "K1"

- When AB is not present in the before state, Add the track AB (evidence: R06-001)
- When AB is present in the before state, Do not alter the track AB (evidence: R06-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (R06-004 and R06-008) suggest different edits when AB is connected, but the correct rule must align with the consistent case where AB is absent (R06-001).

## Action "K2"

- When CD is present in the before state, Add BC to the track list. (evidence: R06-002)
- When DE is not present in the before state, Add DE to the track list. (evidence: R06-005)
- When CD is disconnected (no direct track and no indirect path) and AC is present in the before state, Remove AC from the track list. (evidence: R06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting conditions between R06-002 and R06-005 when both CD and DE are present in the before state. The rule must clarify whether multiple edits can be applied simultaneously or if only one is prioritized.

## Action "K3"

- When BE is present in the before state, remove BE (evidence: R06-009)
- When BE is not present in the before state, add BE (evidence: R06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R06-003 and R06-009: R06-003 suggests BE's presence is toggled based on B/E's connection status, while R06-009 states BE is removed if present regardless of status. Training transitions show BE is removed when present in both rules, but R06-003's condition about connection status is not universally enforced in the observed effects.
