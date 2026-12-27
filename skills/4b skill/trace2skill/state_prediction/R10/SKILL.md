---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Inspection Pair Rules
- **K1 (AB)**: Add AB if the pair is disconnected or indirect; remove AB if the pair is direct.
- **K2 (CD)**: Remove CD if the pair is direct; add CD if the pair is disconnected or indirect.
- **K3 (BE)**: Add BE if the pair is disconnected or indirect; remove BE if the pair is direct.

### Track Presence Rules
- **Addition**: If the track is not present, add it as a direct connection.
- **Removal**: If the track is not present, removal has no effect.

### Relationship Evaluation
For each inspection pair:
1. Check if the track exists (direct)
2. If not, check for indirect paths through other stations
3. If neither exists, mark as disconnected

### Action Impact
- Adding a track: Check if it creates a direct connection
- Removing a track: Check if it breaks all connections

### Success Examples
- Removing CD disconnects C-D
- Adding BC connects C-D indirectly
- Adding BD connects A-B directly
