---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Relationship-Based Track Editing
- **Always target inspection pair's track**: Edits must modify the track directly associated with the inspection pair's stations (e.g., AB for K1, BE for K3).
- **Check track existence before removal**: If the inspection pair's track is present, remove it. If absent, add it.
- **Assess pre-press relationship**: Determine if stations are direct (track exists), indirect (connected via other stations), or disconnected (no route) before applying the action.

### Key Strategies
- For "direct" relationships, add/remove the track based on goal connectivity
- For "indirect" relationships, add a connecting track that creates a direct path
- For "disconnected" relationships, add a track that bridges the gap

### Key-Target Mappings
- K1: AB
- K2: CD
- K3: BE

### Relationship Check
Before applying an action:
- Classify the inspection pair as direct (track exists), indirect (connected via others), or disconnected (no path)
- Use this classification to determine the appropriate track modification

### Example Cases
K1 (AB): If AB is present, remove AB. If AB is absent, add AB.
K2 (CD): If CD is present, remove CD. If CD is absent, add CD.
K3 (BE): If BE is present, remove BE. If BE is absent, add BE

### Prioritize Goal-Related Tracks
When an inspection pair is part of the goal state and missing, add the track.

### Remove Obstacles
If an inspection pair is not part of the goal state and exists, remove the track.

### Example Workflows
1. Add CD (K2) to connect C-D
2. Add BD (K3) via BE relationship
3. Remove CE when redundant
4. Verify all inspection pairs maintain direct/indirect connectivity
