---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Verify Inspection Pair Presence**: Confirm the inspection pair exists in the current state. If absent, the action must add it.
2. **Align with Relationship**: Edits must directly affect the inspection pair's relationship (e.g., BE for K3), not unrelated tracks.
3. **Track Targeting**: Always apply edits to the track directly specified by the inspection pair (AB for K1, CD for K2, BE for K3). Do not modify unrelated tracks.
4. **State Consistency**: Maintain connectivity for disconnected pairs by adding direct tracks. For indirect pairs, add a new track to create direct connection. Avoid removing critical tracks unless the action explicitly targets their removal via the inspection pair.

### Relationship Handling
- **Direct**: Add/remove the track between the pair.
- **Indirect**: Ensure path exists through existing tracks. Only add new tracks when needed.
- **Disconnected**: Add a track to create a path.

### Key Strategies
1. **Prioritize Inspection Pairs**: Focus on K1=AB, K2=CD, K3=BE for critical track edits.
2. **Pre-Press Relationship Check**: Classify pairs as direct/indirect/disconnected before applying actions.
3. **Goal Alignment**: Add tracks for goal-related connections; remove redundant non-goal tracks.
4. **Consistent Button Actions**: Apply the same edit (add/remove) for a button based on the current state of the inspection pair's relationship.
5. **Redundant Track Removal**: Remove redundant direct tracks if the pair is already connected via alternative routes.
6. **Goal-Driven Modification**: Prioritize tracks that directly contribute to achieving the target configuration.
