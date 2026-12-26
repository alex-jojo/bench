# One-Step State Transitions

## Action "K1"

- When direct, remove BD if present (evidence: R08-008)
- When indirect, add AB (evidence: R08-001)
- When disconnected, add CE (evidence: R08-004)

The effect is unknown when no single branch applies.

### Unresolved

- Determining the relationship (direct/indirect/disconnected) requires checking connectivity between A and B, which may not be explicitly encoded in the before state's track list. The rule assumes the system can infer connectivity from the track list, but this is not explicitly stated in the training data.

## Action "K2"

- When pre-press-relationship of CD is direct, add AC (evidence: R08-002)
- When pre-press-relationship of CD is disconnected and DE is absent, add DE (evidence: R08-005)
- When pre-press-relationship of CD is indirect, remove BC (evidence: R08-007)

The effect is unknown when no single branch applies.

## Action "K3"

- When BE is connected, remove BE (evidence: R08-009)
- When BE is disconnected, add CD (evidence: R08-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions in R08-006 show AD removal when BE is disconnected, which is not explained by the rule that adds CD in such cases.
