---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Button-Track Mapping
Each button press must exclusively modify the track pair specified in `inspection_pairs`: K1=AB, K2=CD, K3=BE. No unrelated tracks (e.g., AE, AC) may be altered. Verify the exact pair before any modification.

### Inspection Pair Toggle Protocol
1. Identify the inspection pair from the pressed button (e.g., K3 → BE)
2. Check if the pair's track exists in the `before` state
3. Toggle the track: add if absent, remove if present
4. Leave all other tracks unchanged
5. Verify the after state contains only the toggled track from the inspection pair

### Toggle Logic and Presence Check
Button actions toggle track presence: add if absent, remove if present. For the assigned pair: check existence in the pre-action state, then toggle. All other tracks retain their pre-action state.

### Goal-Driven Modifications
Only tracks present in the goal state may be added/removed. No extraneous tracks (e.g., DE) should be introduced. After modification, confirm: (1) the edited track matches the button's inspection_pair, (2) no other tracks were modified, (3) added tracks exist in the goal state.

### Relationship-Driven Edits
- **Disconnection Priority**: If the assigned pair is *disconnected*, add a track between them (e.g., DE when CD is disconnected). If the pair is *direct*, consider removing a different track (e.g., BE when BE is direct). If *indirect*, resolve the indirect path before adding new tracks.
- **Indirect Path Handling**: If the assigned pair is indirectly connected, either remove an intermediate track (e.g., K1 removing BE from A-E-B path) or add a direct track between them (e.g., K2 adding CD when C-D are connected via E).
- **Indirect Addition Rule**: When adding a track between stations with an indirect connection (e.g., A-B-C), prioritize creating the direct link (A-C) to close the network gap.

### Context-Dependent Action Evaluation
- **State Check**: Before acting, verify if the target pair is directly connected, indirectly connected, or disconnected to determine if the action will add/remove the track.

### Goal Track Preservation
Do not remove tracks that are part of the goal state unless explicitly required to reach it. If a track is present in the goal, assume it must remain intact until the final step unless the action explicitly targets it.

### Early Removal & Redundancy Check
- Remove tracks not part of the inspected pair if they are redundant (e.g., AD removed when K3 was pressed for BE). Prioritize tracks that do not contribute to the goal state.

### Goal-Aligned Track Addition
- Add tracks that appear in the goal state even if they are not part of the inspected pair (e.g., AE added via K2 when CD was the inspected pair). This bridges gaps toward the target configuration.

### Direct Connection Toggle
- When the assigned pair has a direct track, pressing the button removes it (e.g., K3 removing BE in step 1). This eliminates redundant direct connections.

### Button Iteration Policy
- Use the same button multiple times if its effect changes with the map state (e.g., K3 adding BE then DE). Always verify connectivity after each press.

### Verification Requirements
- **Action-target exclusivity**: Only the assigned pair's track may change.
- **Goal alignment**: Ensure modifications align with required goal tracks (e.g., BD).
- **No force-add/remove**: Toggling is the only allowed operation for the assigned pair.

### Immediate Goal Verification
After every button press, check if the goal state is achieved. If so, halt further actions to prevent undoing progress (e.g., adding DE then later removing it unnecessarily).
