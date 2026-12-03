name: r06-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rule
Pressing a button toggles the track between its inspection_pair stations (e.g., K1 toggles AB), with classification determined by track presence before the press. Other tracks remain unchanged.

### Classification Rule
For the assigned pair, classify as:
- **direct**: Track exists between the pair
- **indirect**: Track does not exist but alternative routes exist
- **disconnected**: No route exists

### Guardrails
1. Each button press ONLY modifies the track explicitly defined in its inspection_pair (e.g., K1 affects AB, K2 affects CD, K3 affects BE)
2. Classification considers only the direct track between the pair and its presence/absence, ignoring other tracks