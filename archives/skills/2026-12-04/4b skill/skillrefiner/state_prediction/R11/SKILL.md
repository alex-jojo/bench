name: r11-next-state
description: Predict the complete state after one action.

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Rules
- Button K1 toggles track AB
- Button K2 toggles track CD
- Button K3 toggles track BE

### State Adjustment Rules
When a button is pressed:
1. If the inspection pair is disconnected, add the track between them.
2. If the inspection pair is connected, remove a track that is causing a disconnection in the current map state.

### Classification Rules
Classify pairs as:
- direct: track is present and directly connects the stations
- indirect: track is absent but stations are connected via other tracks
- disconnected: no route connects the stations