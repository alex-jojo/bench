---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Targeting
1. The inspection pair (e.g., K1: AB) **uniquely determines** the track to modify. Always target the exact pair's stations (AB for K1, CD for K2, BE for K3). The button's relationship defines the exact track to add/remove, not arbitrary connections.

2. **Exact Track Targeting**: Each button press toggles only the track corresponding to its inspection pair (e.g., K1 affects AB, K3 affects BE). No other tracks are modified.

3. **Consistent Edits**: The same button-relationship pair (e.g., K3→BE) always performs the same action (add/remove) on the specified track, regardless of map state.

4. **Track Alignment Check**: Verify the edit track exactly matches the inspection pair's specified track (e.g., K3 must target BE, not DE). Misalignment causes incorrect state transitions.

5. **Goal Track Preservation**: Before removing any track, confirm it is not critical to the goal state. Tracks explicitly required for the goal must remain present throughout all actions.

### Button-to-Track Mapping
- **K1** toggles track AB
- **K2** toggles track CD
- **K3** toggles track BE

### Relationship Logic
Determine the pre-press relationship (direct/indirect/disconnected) for the inspection pair before applying actions. For example:
- If K3's inspection pair (BE) is disconnected, the action adds BE;
- If BE exists, it removes it.

### Pre-Action Verification
1. Check if the target track (e.g., AB for K1) exists in the current map.
2. For additions: if absent, create it (direct connection);
3. For removals: if present, remove it (breaks existing routes).

### Verified Action Patterns
- **K1 (AB)**: Adds AB when disconnected (indirect connection via other tracks);
- **K2 (CD)**: Removes CD when directly connected (disconnects pair);
- **K3 (BE)**: Adds BE when disconnected (indirect connection via other tracks).

### Goal Alignment Check
Ensure edits directly contribute to achieving goal tracks (BE, DE). Avoid adding unused tracks like CE or DE unless necessary for connectivity.
