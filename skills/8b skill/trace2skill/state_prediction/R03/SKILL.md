---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Track Mapping
- **K1 (AB)**: Toggles AB track presence (adds if absent, removes if present) based on pre-press relationship (direct/indirect/disconnected).
- **K2 (CD)**: Toggles CD track presence (adds if absent, removes if present) based on pre-press relationship.
- **K3 (BE)**: Toggles BE track presence (adds if absent, removes if present) based on pre-press relationship. No other tracks are modified.

### Relationship Checks
Always verify the pre-press relationship (direct/indirect/disconnected) for the inspection pair before applying actions. Edits are state-dependent and follow the inspection_pairs mapping (K1: AB, K2: CD, K3: BE).

### Validation Requirements
1. **Post-action verification**: Confirm the inspection pair track (e.g., AB for K1) is present/absent as expected after the toggle.
2. **State precision**: Ensure no unintended additions/removals occur. Only the designated track (AB/CD/BE) is modified.
3. **Critical track preservation**: If a track is required for the goal state, ensure it remains intact unless explicitly toggled by its assigned button.
