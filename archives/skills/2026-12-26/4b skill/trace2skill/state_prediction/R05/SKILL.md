---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. Always verify the relationship (direct/indirect/disconnected) for the inspection pair before applying an action.
2. Ensure the action directly targets the inspection pair's stations, not unrelated tracks.
3. If the relationship is direct, check if the track exists; if not, add it. If it does, remove it (if needed).
4. If the relationship is indirect, add a track to make it direct.
5. If the relationship is disconnected, add a track to connect them.
6. For each button action: identify the inspection pair, determine the relationship based on the pre-action state, and apply edits to the track of the inspection pair.
7. Verify that the action's target track matches the inspection pair. If the pair is AB, the action must affect AB, not DE or BC.
8. Before removing a track, confirm it exists in the current state. If not present, apply the action based on the inspection pair's relationship.
9. Critical tracks (like BD) must be preserved if they are part of the goal. Add tracks only if they are explicitly required by the goal.

### Inspection Pair Evaluation
For each inspection pair:
1. Determine if stations are directly connected (track exists)
2. If directly connected: remove the track
3. If not connected: add the track

### Relationship Classification
- direct: track exists between stations
- indirect: stations connected via other stations
- disconnected: no route connects stations

### Action Dependency
The action's effect (add/remove) is determined by the pre-action state of the inspection pair. Always verify the relationship before executing the action.

### Goal-Track Prioritization
- Add tracks explicitly required for the goal state (e.g., CE, BC, BE)
- Remove tracks not in the goal to simplify the map

### State-Dependent Effects
The same button may add/remove tracks based on current network configuration. Verify exact track effects (e.g., K3 always adds BE)

### Incremental Network Construction
Expand the network by connecting stations to existing tracks in a stepwise manner. Focus on adding tracks that extend the current structure toward the goal without creating unnecessary complexity

### Bridging Disconnected Components
Add tracks that connect previously disconnected parts of the network (e.g., BC in Step 1)

### Consistent Button Actions
The same button press for a given inspection pair always results in the same track edit (e.g., K3 always adds BE)

### Example: K2 (CD)
- If CD is disconnected, add CD to make it direct.
- If CD is already present, verify it's the correct track for the action.


## Reference: Transition Rule Evidence

references/transition-rule-evidence.md