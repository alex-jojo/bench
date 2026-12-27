---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Validate Track Existence**: Confirm the inspection pair's track exists in the current state. If absent, the action must add it.
2. **Determine Relationship**: For each inspection pair, assess as:
   - Direct: Track exists between the two stations.
   - Indirect: Stations are connected via other stations but no direct track.
   - Disconnected: No route connects the stations.
3. **Apply Exact Action**: Based on relationship, add/remove the inspection pair's specific track (e.g., AB for K1). Same button+relationship always triggers same edit.
4. **Target Inspection Pair Only**: Edits must modify the track directly associated with the inspection pair. Do not alter unrelated tracks.
5. **Preserve Goal-Relevant Tracks**: Do not remove tracks explicitly required for the goal. Removals only affect existing tracks.

Always map keys to their designated inspection pairs (e.g., K1: AB, K2: CD, K3: BE) for accurate track modifications.

When pressing an inspection pair:
- The action specifically modifies the track between the pair's stations.
- Verify the pre-press relationship using the track map.
- If the pair is directly connected, remove the track.
- If disconnected, add the track.
- Always check the exact target track (e.g., BE for K3).

For K1 (AB): If the relationship is indirect, remove BE.
For K2 (CD): If the relationship is indirect, add CD.
For K3 (BE): If the relationship is direct, remove BC.
