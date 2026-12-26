---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Correspondence
Each button strictly modifies its inspection_pair's track (e.g., K1→AB, K2→CD, K3→BE). Verify the target track's state (exists/absent) before applying actions. If present, remove it; if absent, add it. Never modify unrelated tracks.

### Inspection Pair Validation
1. Confirm the button's inspection_pair matches the target track (e.g., K3 only affects BE). 2. Validate state changes post-action: pressing K1 must only affect AB, not AC. 3. Cross-check pre/post states for all applicable cases to prevent unintended modifications.

### Track Preservation
Preserve tracks critical for goal connectivity or existing in the goal state. Only modify tracks explicitly not required for the goal configuration.

### Strategic Toggling
- **Add tracks**: Prioritize direct connections between disconnected components (e.g., K3:BE). - **Remove tracks**: Eliminate redundant paths not contributing to goal connectivity.

### Button Evaluation Checklist
1. Classify the inspection_pair's relationship (direct/indirect/disconnected). 2. Prioritize buttons adding tracks required by the goal. 3. Remove non-goal tracks to simplify the network. 4. Apply actions incrementally to ensure progress. 5. Verify state changes match expected outcomes.


## New Section

## Connection Type Validation
Before pressing a button, classify the inspection pair's relationship:
- **Direct**: Track exists between stations.
- **Indirect**: Stations connected via other tracks.
- **Disconnected**: No path exists. Always validate this before deciding to add/remove tracks.