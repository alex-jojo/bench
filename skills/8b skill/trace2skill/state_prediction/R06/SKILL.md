---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Rule
1. The inspection pair (e.g., K1: AB) defines the exact track modified by the button press. Always verify the button's target track matches its inspection pair before applying.
2. **State-aware toggling**: Check if the inspection-pair track exists in the before-state map. A press removes it if present, adds it if absent. Do not assume track states.

### Inspection Pair Fidelity
Always verify the button's designated inspection pair (e.g., K2 → CD) before applying changes. Incorrectly targeting other tracks (e.g., K2 → DE) causes unintended modifications.

### Goal Track Preservation
Never remove tracks in the goal state (e.g., AB, BE, AE) unless explicitly required by the action. Verify goal tracks remain intact before and after each button press. Preserve all required connections throughout steps.

### Pre-Press Relationship Analysis
1. **Identify the inspection pair's relationship**: Check if stations are *directly connected* (track exists), *indirectly connected* (via other stations), or *disconnected*.
2. **Apply button edits based on state**: For K1/K2/K3, modify the track in `inspection_pairs` according to pre-press conditions. For example:
- K1 (AB) adds AB if absent (direct connection);
- K3 (BE) removes BE if redundant (simplify map);
- K2 (CD) may add/remove tracks based on context.

### State Validation
After each action, audit that only the inspection pair's designated track was modified. If unintended changes occur (e.g., K3 removing AD instead of BE), re-evaluate state transition logic. Confirm all goal tracks remain present and connections match the inspection pair's relationship (direct/indirect/disconnected).
