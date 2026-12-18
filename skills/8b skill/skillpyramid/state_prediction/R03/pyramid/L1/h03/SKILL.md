---
name: state-prediction-r03-h03
description: |
  Skill: Track Relationship and Button Effect Analysis with Track Presence Check
---

## Skill: Track Relationship and Button Effect Analysis with Track Presence Check

### Supported Rules
1. **Direct/Indirect/Disconnected Classification**:
   - **Direct**: A direct track exists between the inspection pair stations.
   - **Indirect**: No direct track, but a path exists through other stations.
   - **Disconnected**: No path exists between the stations.

2. **Button Edit Logic**:
   - **K1 (AB)**: Removes the track `BE` when pressed. 
   - **K2 (CD)**: Removes the track `BD` when pressed.
   - **K3 (BE)**: Adds the track `DE` when pressed.

### Applicability
- **K1 (AB)**: In the initial state, `AB` is disconnected (no direct track), but `A` and `B` are indirectly connected via `E` (AE → BE). Pressing K1 removes `BE`, breaking the indirect connection.
- **K2 (CD)**: In the initial state, `CD` is indirectly connected via `E` (CE → BE → BD). Pressing K2 removes `BD`, severing the indirect path.
- **K3 (BE)**: In the initial state, `BE` is directly connected. Pressing K3 adds `DE`, expanding connectivity.

### Observations from Trajectory H03
- **K1 (AB)**: Pre-press relationship is **indirect** (via `E`). Post-press, `BE` is removed, disconnecting `A` and `B`.
- **K2 (CD)**: Pre-press relationship is **indirect** (via `E` → `B` → `D`). Post-press, `BD` is removed, disconnecting `C` and `D`.
- **K3 (BE)**: Pre-press relationship is **direct**. Post-press, `DE` is added, creating new indirect paths.

### Workflow
1. [reuse skill: track-presence-check | when: inspecting track presence | provides: direct/indirect/disconnected classification]
2. Analyze button edit logic to determine track modifications:
   - **K1 (AB)**: Removes `BE` when pressed. 
   - **K2 (CD)**: Removes `BD` when pressed.
   - **K3 (BE)**: Adds `DE` when pressed.
3. Evaluate post-press connectivity based on modified track state.

### Verification
- Confirm track presence/absence via `track-presence-check` for the inspection pair.
- Validate indirect paths using the current track configuration after applying button edits.

### Constraints / Guardrails
- Relies on accurate map state for track presence checks.
- Assumes button edit logic is correctly applied to the map state.
- Does not handle dynamic track additions/removals outside defined button rules.

### Output
- **Direct/Indirect/Disconnected** classification of the inspection pair's pre-press relationship.
- Post-press connectivity analysis after applying button edits.
