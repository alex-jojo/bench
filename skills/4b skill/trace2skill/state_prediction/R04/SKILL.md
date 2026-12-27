---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Verify pre-press relationship**: Analyze the relationship (direct/indirect/disconnected) of the inspection pair in the pre-action state.
2. **Target inspection pair track**: The action must modify the track directly connecting the inspection pair's stations (e.g., K1: AB, K2: CD, K3: BE).
3. **Relationship-specific actions**: 
   - Direct (track exists): Remove the existing track.
   - Indirect (track doesn't exist but stations are connected): Add a track for direct connection.
   - Disconnected (no route): Add a track between the two stations.
4. **Final state validation**: After the action, the final track list must exactly match the goal tracks (AC, CD, CE). Ensure edits preserve essential connections critical to the goal state.
5. **Focus on inspection pair**: The action's effect depends solely on the pre-press state of the inspection pair's relationship.
