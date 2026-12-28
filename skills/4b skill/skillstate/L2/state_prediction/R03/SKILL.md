# One-Step State Transitions

## Action "K1"

- When inspection_pair is AB, add AC (evidence: R03-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in cross_feedback for R03-005 suggests AD may be removed under different conditions, but R03-001's consistent addition of AC across all AB inspection pair transitions is validated by in_bucket examples.

## Action "K2"

- When inspection_pair is CD and CD is not present in before, add CD (evidence: R03-003)
- When inspection_pair is CD and CD is present in before, add AE (evidence: R03-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims between R03-002 (adds AE) and R03-003 (adds CD) for K2 when CD is present. Training data shows both actions are observed, but the same button and relationship must select a single edit. The rule must resolve this ambiguity by prioritizing the pre-press relationship of CD (direct/indirect/disconnected) to determine the exact edit.

## Action "K3"

- When BE exists in the before state, remove BE (evidence: R03-009)
- When BE does not exist in the before state, no change (evidence: R03-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (R03-004 and R03-006) suggest additional edits (add DE, remove BC) when BE is disconnected, but these are inconsistent with the observed transitions for R03-009 (removing BE when present). The correct rule is derived from R03-009's consistent transitions, while the other rules are invalid due to contradictions in the training data.
