---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-to-Track Mapping
Each button toggles a fixed track:
- K1 → AB
- K2 → CD
- K3 → BE
Always verify this mapping before predicting state changes.

### Track Toggling Rule
When a button is pressed, the track corresponding to its inspection pair (e.g., K3 → BE) is toggled (added if absent, removed if present). This is the sole track modified by the action.

### Button Action Rules
- **K1**: Toggles AB track (adds if absent, removes if present).
- **K2**: Toggles CD track (adds if absent, removes if present).
- **K3**: Toggles BE track (adds if absent, removes if present).

### Relationship Classification
When analyzing pre-press states:
1. If the inspection pair's track exists, classify as **direct**.
2. If the track does not exist but stations are connected via other routes, classify as **indirect**.
3. If no route exists between stations, classify as **disconnected**.

### Pre-Press Relationship Check
1. Verify if the inspection pair's track exists in the current map.
2. If present: the action will remove it (direct connection).
3. If absent: the action will add it (direct connection).
4. Use this state to classify the relationship (direct/indirect/disconnected) before applying the edit.

### Critical Verification Framework
- **Track Presence Check**: Verify target track exists before removal to prevent unintended deletions.
- **Goal Track Preservation**: Tracks in the goal (e.g., BE, DE) must remain present unless explicitly removed by an action.
- **Single-Track Modification**: Each button press affects exactly one track: the one specified by its inspection pair. No other tracks may be altered.
- **Required Track Protection**: Before removal, confirm the track is not critical for connectivity. If present in the initial state and needed for the goal, avoid deletion unless explicitly allowed.

### Validation Examples
- K2 removes CD when present (success memory H17)
- K3 adds BE when absent (success memory H17)
- K1 toggles AB based on its absence/presence (success memory H17)
