---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Rules
- Always map keys to exact tracks: K1→AB, K2→CD, K3→BE. Never edit tracks like BD or DE for K3.
- For each inspection pair:
  1. Check pre-press relationship (direct/indirect/disconnected)
  2. If disconnected, add the track directly specified by the inspection pair
  3. If direct, remove the track (if action is removal)
  4. Validate track presence before editing: add if absent, remove if present

### State-Dependent Effects
Same key may affect different tracks based on current state. Analyze connectivity before editing.

### Prohibition
Never modify tracks involving stations outside the inspection pair.

### K1 (AB)
- Direct/Indirect: Remove track AC
- Disconnected: Add track AB

### K2 (CD)
- Direct: Remove track CD
- Indirect: Add track BC
- Disconnected: Add track CD

### K3 (BE)
- Direct: Remove track BE
- Indirect: Remove track CE
- Disconnected: Add track BE

### Key Principles:
1. Target only the track directly specified by the inspection pair. Never modify unrelated tracks.
2. For K3: Toggle BE's presence based on current state. Check explicitly before acting.
3. State tracking is critical. Never assume a track's presence; verify it explicitly.
4. Budget Constraint: Each action must directly contribute to the goal. Avoid redundant operations.
