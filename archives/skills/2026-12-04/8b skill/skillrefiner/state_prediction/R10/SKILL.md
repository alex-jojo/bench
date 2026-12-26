name: r10-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rules
1. Button presses ONLY toggle tracks between their assigned inspection pair (e.g., K1 toggles AB exclusively)
2. For any inspection pair, check if the track exists (direct). If not, determine if stations are connected via other tracks (indirect). If neither, classify as disconnected.
3. Pressing a button toggles the track for its inspection pair (e.g., K1 toggles AB), creating a direct connection if absent or removing it if present, and updating connectivity states accordingly.

### Guardrails
- When classifying station pairs before a button press, always check for existing direct tracks first. If none exist, evaluate if indirect routes through other stations provide connectivity.
- State transitions follow predictable toggle patterns for each button, with classification depending on current track state and existing indirect connections