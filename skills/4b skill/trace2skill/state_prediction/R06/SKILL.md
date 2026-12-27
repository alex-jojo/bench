---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Track Mapping
- Always use the inspection pair directly specified by the key (e.g., K2 must target CD, not DE)
- Edits must target the track exactly specified in the inspection pair (e.g., K1 → AB, K3 → BE)

### Validation Checklist
- Before removal: Confirm the track exists in the current state
- Before addition: Ensure the track is not already present
- For K1-K3: Match the inspection pair to the exact track (AB/CD/BE)

### State-aware Button Effects
Button actions depend on the current track map state. If the inspection pair's relationship is *direct* (track exists), the button removes it. If *indirect* (track exists via other routes), the button adds a new track. If *disconnected*, the button adds the direct track.

### Relationship Determination
Before pressing, assess the inspection pair's relationship:
- *Direct*: Track exists between stations
- *Indirect*: Track exists via other stations
- *Disconnected*: No route connects stations

### Inspection Pair Actions
For K1 (AB):
- Add AB when A and B are disconnected.
- Remove AB when it's already present (even if other tracks exist).

For K2 (CD):
- Add CD when C and D are disconnected.
- Remove CD when it's already present.

For K3 (BE):
- Add BE when B and E are disconnected.
- Remove BE when it's already present.

When removing a track:
1. Check if the stations were directly connected (direct) or indirectly connected (indirect) before the action.
2. After removal, verify if the stations remain connected via other tracks. If not, the relationship becomes disconnected.
3. Always compare pre-action and post-action states to confirm the relationship change.

### Direct/Indirect Rules
- When the inspection pair is directly connected: Add the track if absent; retain if explicitly required
- When indirect or disconnected: Remove the track unless it's part of the goal state
