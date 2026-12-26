---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Focus
Edits must directly modify the track associated with the inspection pair (e.g., AB for K1, CD for K2, BE for K3). Never alter tracks unrelated to the pair (e.g., AC for K1). Examples:

- K1 (AB): Modify AB, not AC or AD.
- K2 (CD): Modify CD, not CE or DE.
- K3 (BE): Modify BE, not BD or BC.

### Relationship Verification
Before editing, determine if the inspection pair is:
- **Direct**: Track exists between the stations.
- **Indirect**: Stations are connected via other stations.
- **Disconnected**: No route connects the stations.
This dictates the edit type (add/remove/keep).

### Track Existence Validation
Do not remove a track if it does not exist in the current state. Only add/remove tracks that are part of the inspection pair.

### Goal Alignment
Ensure each action contributes to the goal state. Only add/remove tracks that match the target configuration in the inspection pairs.

### Consistency Rule
Same button and relationship always apply the same edit (e.g., K1:AB always adds/removes AB track)

### Redundancy Removal
Remove tracks not explicitly required for the goal. Only retain tracks that are part of the inspection pairs or critical for connectivity.

### Strategic Track Addition
Add tracks to connect disconnected stations when the inspection pair is disconnected. Example: Add DE to connect E when BE is disconnected.
