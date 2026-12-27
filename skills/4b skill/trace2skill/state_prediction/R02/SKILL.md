---
name: r02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Relationship Check
For each inspection pair:
- **Direct**: Add the track if it doesn't exist (even if alternative routes exist)
- **Indirect**: Add the track if stations are connected through other stations
- **Disconnected**: Add the track if no route exists between stations

### Track Presence Check
Before applying an action:
- If the track exists, do nothing for removal actions
- If the track doesn't exist, add it for addition actions

### K1 (AB)
- Direct track: Add AB if not present
- Indirect: Add AB if A and B are connected via other stations
- Disconnected: Add AB if no route exists between A and B

### K2 (CD)
- Direct track: Remove CD if present
- Indirect: Remove CD if stations are connected via other stations
- Disconnected: Remove CD if no route exists between C and D

### K3 (BE)
- Direct track: Add BE if not present
- Indirect: Add BE if B and E are connected via other stations
- Disconnected: Add BE if no route exists between B and E
