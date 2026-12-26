```markdown
---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action
Toggle the track between the two stations in the inspection pair (e.g., K3 toggles BE) **only**. Do not modify other tracks or depend on arbitrary state conditions.

### Classification
Classify pairs as:
- direct: track is present between the stations
- indirect: track is absent but stations are connected via other stations
- disconnected: no route connects the stations

### Network Connectivity
When adding a track, check for indirect connections through existing tracks before classifying pairs as 'disconnected'.
```