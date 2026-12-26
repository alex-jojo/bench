---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Rules
- **K1 (AB)**: Toggles AB track (adds if absent, removes if present)
- **K2 (CD)**: Toggles CD track (adds if absent, removes if present)
- **K3 (BE)**: Toggles BE track (adds if absent, removes if present)

### Verification Steps
1. Confirm inspection pair's pre-action state (direct/indirect/disconnected)
2. Validate target track's presence/absence before modification
3. Ensure no unrelated tracks are modified
4. Verify goal tracks remain present unless explicitly targeted

### Relationship Determination
- **Direct**: Track exists between pair
- **Indirect**: No direct track but connected via others
- **Disconnected**: No path exists

### Completion Validation
Cross-check final state against all goal tracks. Missing/incorrectly modified tracks (e.g., BC, BD) cause task failure.
