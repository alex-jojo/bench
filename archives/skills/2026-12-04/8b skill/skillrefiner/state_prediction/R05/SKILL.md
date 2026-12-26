## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rule
When pressing a button, toggle the track between its inspection_pair (K1: AB, K2: CD, K3: BE) exactly. Classify the pair as:
- **direct**: Track exists and no alternative paths
- **indirect**: Connected via other tracks
- **disconnected**: No path exists

### Guardrails
1. Only toggle tracks explicitly defined in inspection_pairs. Do not modify other tracks.
2. Evaluate connectivity based on the current map state and existing routes before applying the toggle.

### Strategic Guidance
Prioritize pressing buttons for disconnected pairs to add tracks that create new connections. Recognize that adding a track can resolve disconnected pairs via direct linkage or indirect pathways through existing tracks.