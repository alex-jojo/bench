name: r04-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rules
1. **Button scope**: Pressing a button toggles only the track explicitly defined in inspection_pairs (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). No other tracks may be modified.
2. **Track presence**: Classification before the press is 'direct' if the inspection_pair track exists, 'disconnected' if it does not. Indirect connections are not considered before the press.
3. **State dependency**: The classification (direct/indirect/disconnected) is determined solely by the pre-action state of the inspection_pair track and existing tracks.

### Guardrails
- Button presses cannot create or remove tracks outside inspection_pairs.
- Classification before the press is strictly based on direct track presence, not indirect routes.