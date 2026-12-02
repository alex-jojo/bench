---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Logic
- Toggle the track in the inspection_pair: if present, remove it; if absent, add it (e.g., K1=AB toggles AB, K3=BE toggles BE).
- Button actions must only modify the track directly in the inspection_pair (e.g., K2=CD affects CD, not BC).

### Key-Track Associations
- K1: AB
- K2: CD
- K3: BE

### Verification Steps
- Always check the pre-action state of the target track.
- If the action depends on existing tracks (e.g., BE's removal depends on CE's presence), re-evaluate the map state before applying the change.

### Goal-Oriented Track Management
- Prioritize adding tracks required for the goal (e.g., AB, BE) and remove redundant tracks (e.g., CD) that don't contribute to the target state.
- When removing tracks, prioritize stations linked to the first station in the inspection pair (e.g., K1: AB → check tracks connected to A).

### Inspection Pair Classification
- **Direct**: Add the track if it's not already present.
- **Indirect**: Add the track if it creates a new direct connection.
- **Disconnected**: Add the track if it connects two previously disconnected components.

### Iterative Button Use
- Repeating the same button press toggles track presence.
- Build the goal state step-by-step through sequential track additions.
- Prioritize gap-connecting tracks (e.g., CE, BE) that bridge station gaps in the goal state.

### Dynamic Adaptation
- The same button may have different effects based on current track configuration.
- Adjust strategies based on the map's state after each action.
- Verify the map's state after each press to guide subsequent decisions.


## Reference: Inspection Pair Validation

Use this reference when:
- Confused about track-state dependencies
- Need examples of inspection_pair enforcement

### Example 1: K1 (AB)
If AB exists: Remove it
If AB doesn't exist: Add it

### Example 2: K3 (BE)
Always modify BE, never CE or other tracks