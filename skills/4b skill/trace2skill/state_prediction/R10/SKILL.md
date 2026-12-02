---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key Action Constraints
- Each button press only modifies the track directly associated with its key (as per inspection_pairs)
- Removals are only allowed if the track exists in the current state
- Adding tracks is only allowed if the key's action is explicitly defined to add, not infer from other tracks

### Inspection Pairs Mapping
Always use the inspection_pairs mapping: K1→AB, K2→CD, K3→BE. Verify track existence before modifying. Button actions must strictly align with inspection_pairs (e.g., K2 always affects CD, not other tracks). Added tracks must be explicitly required for the goal.

### Track Toggling Logic
Each button action toggles the presence of the track in its inspection pair. Verify the current state of the track before pressing the button. Avoid removing tracks explicitly required in the goal configuration.

### State Dependency Checks
Always verify the map's state before pressing the button. The same key can add/remove tracks based on current configuration.

### Connectivity Steps
Add tracks in an order that progressively connects all required stations. Use incremental addition (e.g., BC, BD, BE) and iterative removal of non-critical tracks.

### Track Prioritization
Focus on critical tracks from inspection_pairs (e.g., AB, BE). Remove non-critical tracks that don't contribute to the goal. Avoid unnecessary connections (e.g., CD was removed in H19).
