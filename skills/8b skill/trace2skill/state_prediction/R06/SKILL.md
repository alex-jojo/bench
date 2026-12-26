---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-to-Track Mapping
| Button | Toggled Track |
|--------|---------------|
| K1     | AB            |
| K2     | CD            |
| K3     | BE            |

### Button Track Toggles
- **K1 (AB)**: Toggles AB track state (adds if absent, removes if present). Direct connection only.
- **K2 (CD)**: Toggles CD track state (adds if absent, removes if present). May indirectly affect connectivity via existing tracks.
- **K3 (BE)**: Toggles BE track state (adds if absent, removes if present). Direct connection only.

### Critical Verification Steps
1. **Inspection Pair Correspondence**: Confirm the action only modifies the track explicitly stated in `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE). 
2. **Track Toggle Consistency**: Verify the action toggles the expected track (add if absent, remove if present) based on the inspection pair, without affecting unrelated tracks.
3. **Post-action State Check**: After each step, ensure only the inspection pair's track is modified and no unintended tracks (like DE) are added.

### Validation Protocols
- **Pre-action Checks**: 
  - Confirm the inspection pair's track exists before attempting removal.
  - Ensure all goal tracks are explicitly targetable by available buttons.
- **State Validation**: 
  - Preserve goal tracks: If a track exists in the goal state, it must remain present unless explicitly removed by an allowed action.
  - Monitor action budget: Track additions/removals to ensure no unnecessary edits exceed the allowed steps.
- **Indirect Connection Handling**: Indirect routes (e.g., via CD) are permitted but not classified as direct connections. Never infer track modifications beyond the inspection pair's defined track.

### Goal Track Preservation
- **Invariant Check**: All tracks in the goal state must remain present throughout all steps. If a track disappears, it must be explicitly re-added in a subsequent step. Do not infer removals from indirect effects.
