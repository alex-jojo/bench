# One-Step State Transitions

## Action "K1"

- When AB is direct, add DE (evidence: R05-005)
- When AB is indirectly connected (AC present in before state), remove AC (evidence: R05-006)
- When AB is disconnected, add AB (evidence: R05-001)

The effect is unknown when no single branch applies.

### Unresolved

- Determining indirect connection requires checking for paths between A and B, which isn't explicitly captured in the training data. The presence of AC in before state is used as a proxy for indirect connection in R05-006, but this may not hold universally.

## Action "K2"

- When CD is direct, remove CD (evidence: R05-009)
- When CD is disconnected, remove AE (evidence: R05-007)
- When CD is indirect, add BC if not present (evidence: R05-002)

The effect is unknown when no single branch applies.

## Action "K3"

- When BE is indirect, add BE (evidence: R05-003)
- When BE is disconnected, add CE (evidence: R05-004)
- When BE is direct, remove BD (evidence: R05-008)

The effect is unknown when no single branch applies.
