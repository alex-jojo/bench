---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Mapping
For K1 (AB): Track modification targets AB
For K2 (CD): Track modification targets CD
For K3 (BE): Track modification targets BE

### Relationship Definitions
- **Direct**: Track exists and connects stations
- **Indirect**: Track doesn't exist but stations are connected via other tracks
- **Disconnected**: No route connects stations

### Action Rules
For K1 (AB):
- If direct: Remove AB (direct → disconnected)
- If disconnected: Add AE (disconnected → direct)

For K2 (CD):
- If indirect: Add BC (indirect → direct)
- If direct: Add AD (direct → indirect)

For K3 (BE):
- If indirect: Add CE (indirect → direct)
- If disconnected: Add BE (disconnected → direct)

### Validation
Before editing:
1. Verify track existence for K1/ K3
2. Confirm relationship type for all pairs
After editing:
1. Ensure goal tracks (AE, BC, BE) are present
2. Match post-action state exactly
