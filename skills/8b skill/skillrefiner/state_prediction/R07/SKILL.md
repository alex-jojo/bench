---
name: r07-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Button behavior
For each button press, the action toggles the inspection pair track based on its pre-press relationship:
- **K1 (AB):**
  - If direct (AB exists): remove AB
  - If disconnected: add AC
- **K2 (CD):**
  - If direct (CD exists): remove CD
  - If disconnected: add BE
- **K3 (BE):**
  - If direct (BE exists): remove BE
  - If disconnected: add DE

## Relationship classification
Before pressing a button, classify the inspection pair's relationship:
1. **Direct:** Track exists between the stations.
2. **Indirect:** No direct track, but connected via other stations.
3. **Disconnected:** No route connects the stations.

## Edge cases
- If the button's action modifies non-inspection pair tracks (e.g., K1 adding CE in H05), this is an unresolved exception and does not affect the general rule.
- Conflicting observations (e.g., H11, H12) are noted as exceptions but do not override the primary toggle logic.

## Example
If K3 (BE) is pressed when BE is disconnected (no track or route), add DE. If BE is direct (track exists), remove BE.

