---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Targeting
Always toggle **only** the track between the stations in the inspection pair (e.g., K1 targets AB, K3 targets BE). Edits must strictly follow the inspection pair's assigned track. Do not modify unrelated tracks.

### Toggle Logic
A button press toggles the presence of its assigned track: if it exists, remove it; if absent, add it. Check the pre-action state of the target track before applying the change.

### Pre-Action Checks
1. **Verify inspection_pair mapping**: The button's inspection_pair defines the exact track to edit (e.g., K1 always targets AB). Never assume or infer.
2. **Track existence verification**: Confirm the pre-press existence of the inspection pair's track:
   - If present, the action will remove it, potentially disconnecting stations
   - If absent, the action will add it, creating a direct connection
3. **Goal track preservation**: Do not remove tracks explicitly required in the goal state unless explicitly allowed by the action budget.

### Relationship Assessment
1. **Direct**: A track exists between the stations.
2. **Indirect**: No direct track, but stations are connected via other stations.
3. **Disconnected**: No path exists.

When evaluating an action's effect, always check for direct tracks first. For indirect connections, verify if alternate paths exist through other stations.

### Button Toggle Rules
- **K1 (AB)**: Toggles AB track presence/absence
- **K2 (CD)**: Toggles CD track presence/absence
- **K3 (BE)**: Toggles BE track presence/absence

#### Example: K3's Indirect Effect
Toggling BE may add/remove tracks that create/destroy indirect paths (e.g., adding BD connects B-D, but if D-E is absent, BE remains disconnected). Always trace all possible routes after each edit.

### Final Validation
- Cross-check all tracks in the final state against the goal configuration. Remove any tracks not explicitly listed in the goal (e.g., AB must be absent if not in the target).
