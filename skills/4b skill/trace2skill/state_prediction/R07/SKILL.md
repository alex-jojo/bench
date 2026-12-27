---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Rules

- **K1 (AB)**
  - If direct: Add CE
  - If indirect: Add DE
  - If disconnected: Add BE

- **K2 (CD)**
  - If direct: Add AE
  - If indirect: Add BE
  - If disconnected: Add CE

- **K3 (BE)**
  - If direct: Remove BE
  - If indirect: Add DE
  - If disconnected: Add DE

1. Check the pre-press state of the inspection pair
2. Determine the relationship (direct/indirect/disconnected)
3. Apply the edit based on the current track configuration
4. Verify the post-press state matches the goal

### Relationship Type Guidance
- **Direct**: Track exists between stations
- **Indirect**: Track doesn't exist but stations are connected via other tracks
- **Disconnected**: No path connects stations

### Key Enforcement
- Always target the track directly specified by the inspection pair
- Verify track existence before removal
- Apply same edit for identical key/relationship pairs across all states
