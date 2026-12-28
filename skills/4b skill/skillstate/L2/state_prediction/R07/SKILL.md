# One-Step State Transitions

## Action "K1"

- When inspection_pair AB is disconnected (no direct track between A and B), add track AC (evidence: R07-001)
- When inspection_pair AB is directly connected (AB is present as a track), add track CE (evidence: R07-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R07-001 and R07-004 for K1 when AB is connected/disconnected: The two rules define opposite edits for the same action based on AB's state. However, the training data shows consistent transitions for both conditions, so the conflict is resolved by prioritizing the observed effects over the L1 claims. The rule is derived directly from the training triples, ensuring no contradictions in the next_state.

## Action "K2"

- When inspection_pair CD is disconnected, add track BE (evidence: R07-002)
- When inspection_pair CD is present, remove track CD (evidence: R07-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting effects for K2 when CD is both disconnected and present in the same state.

## Action "K3"

- When the inspection pair BE is directly connected, remove the track AB (evidence: R07-006)
- When the inspection pair BE is disconnected, add the track DE (evidence: R07-005)
- When the inspection pair BE is not present, add the track BE (evidence: R07-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist when BE is directly connected (R07-006 removes AB) and BE is not present (R07-003 adds BE). These conditions are mutually exclusive, so no conflict arises in practice.
