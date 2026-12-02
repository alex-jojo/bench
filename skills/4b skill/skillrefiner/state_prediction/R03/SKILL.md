```markdown
---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Logic
- **Toggle inspection_pair track**: Each button press toggles the presence of the track between the two stations in the inspection_pair (e.g., K1: AB). This action **only affects the track explicitly listed in inspection_pairs**, not other tracks.
- **Classification-based effect**: The action targets the direct track between the pair's stations as per their classification **before** the press. Classification (direct/indirect/disconnected) is determined by the map state **immediately before** the press.
- **No unintended track modifications**: Button presses **must not** add/remove tracks outside the inspection_pair. Any track modifications are strictly limited to the pair in inspection_pairs.

### State Dependency
- The same button and relationship consistently select the same edit (add/remove) based on the pair's state **before** the press.
- Classification of a button pair is determined **exclusively by its connectivity in the state before the press**, not after the action.
```