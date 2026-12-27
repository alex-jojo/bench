---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

For each inspection pair:

- **Direct**: Track exists between stations. Remove the track if present.
- **Indirect**: Stations are connected via other tracks. Add the track if missing.
- **Disconnected**: No route connects stations. Add the track if missing.

**Inspection Pair Targeting**: Edits must directly modify the track between the inspection pair's stations (e.g., K1=AB → edit AB). Do not alter unrelated tracks.

**Consistent Edit Direction**: For the same inspection pair, consistently add or remove the track. Do not alternate actions (e.g., add then remove BE).

**Track Existence Check**: Before removing a track, verify it exists in the current state. If absent, the action has no effect and must be retried.

**Goal Alignment**: Ensure edits directly contribute to the goal track list. For example, K3 (BE) must add BE, not AE.

**Pre-Press Verification**: Always verify the inspection pair's state (direct/indirect/disconnected) before applying the action. For K1/AB: remove AB if direct; add AB if disconnected. For K3/BE: remove BE if direct; add BE if disconnected.
