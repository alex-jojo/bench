---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Targeting
When pressing a key, the action must target the track specified by the inspection pair (e.g., K2 (CD) must modify CD, not unrelated tracks like AC). The action's effect is determined by the inspection pair's track, not other tracks.

### Relationship Evaluation
Before applying an action, evaluate the pre-press relationship (direct, indirect, disconnected) for the inspection pair's stations. For example, if K1 (AB) is disconnected, the action must add AB.

### Specific Rules
- **K1 (AB)**: If directly connected, remove AB. If disconnected, add AB. If indirectly connected, add AB.
- **K2 (CD)**: If directly connected, remove CD. If disconnected, add CD. If indirectly connected, add CD.
- **K3 (BE)**: If directly connected, remove BE. If indirectly connected, add AD. If disconnected, add BE.

### Track Edit Logic
When adding/removing tracks:
- Direct pairs become indirect when tracks are removed
- Indirect pairs become direct when tracks are added
- Disconnected pairs may connect via new tracks

### Consistency Check
Ensure pressing a button for an inspection pair reliably affects the track associated with that pair. If inconsistencies arise, recheck track associations.
