# One-Step State Transitions

## Action "K1"

- When /value/AB, add CE (evidence: R07-004)
- When /value/AB is indirect, remove BD (evidence: R07-008)
- When /value/AB is disconnected, add AC (evidence: R07-001)

The effect is unknown when no single branch applies.

## Action "K2"

- When {"before": {"value": {"contains": "CD"}}}, {"state": {"changes": [{"before": "CD", "op": "removed", "path": "/value"}]}} (evidence: R07-009)
- When {"before": {"value": {"contains": "AD"}}}, {"state": {"changes": [{"before": "AD", "op": "removed", "path": "/value"}]}} (evidence: R07-007)
- When {"before": {"value": {"contains": "BE"}}}, {"state": {"changes": [{"after": "BE", "op": "added", "path": "/value"}]}} (evidence: R07-002)

The effect is unknown when no single branch applies.

### Unresolved

- The indirect and disconnected cases for K2 are not explicitly determined by the before state's tracks alone, requiring further information about the connectivity between C and D beyond simple presence/absence of specific tracks.

## Action "K3"

- When BE is direct, remove AB (evidence: R07-006)
- When BE is indirect, add BE (evidence: R07-003)
- When BE is disconnected, add DE (evidence: R07-005)

The effect is unknown when no single branch applies.

### Unresolved

- The classification of BE's relationship (direct/indirect/disconnected) depends on the pre-press state's connectivity, which is not explicitly defined in the training data. The rule assumes the relationship is determined by the presence of BE or connectivity via other tracks as per the problem description.
