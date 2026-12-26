---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Strategy
Use the inspection pair to determine track edits. For each pair:
1. Check if stations are direct, indirect, or disconnected.
2. Apply edits based on goal state requirements (add/remove tracks).
3. Prioritize disconnected pairs by adding direct tracks (e.g., DE for K3).

### Track Connection Logic
When the pair is direct, add/remove the track if it's part of the goal state. For indirect/disconnected pairs, remove non-goal tracks and add missing connections (e.g., AE for BE).

### Goal-Driven Edits
Focus on tracks in the goal state: add missing tracks (e.g., CD, AE) and remove redundant ones (e.g., CE, AB). Use existing tracks to create indirect paths (e.g., BC + CD = B-E).

### Button Toggle Mechanics
Pressing the same button twice toggles track presence. Use this to precisely control track states.

### Missing Track Priority
Always prioritize adding tracks required for the goal state. Systematically eliminate unnecessary connections.

### Pre-Edit Verification
Check track presence in the pre-press state before adding/removing.
- Do not remove tracks essential for the goal state (e.g., CD, BE) unless they block a required action.
- Always target the track between the inspection pair's stations (e.g., AB for K1).

### Dynamic State Assessment
Evaluate the current network configuration before applying an action. The same button may add/remove tracks depending on existing connections.

### Indirect Connection Strategy
Use indirect relationships to expand connections. Pressing K3 (BE) when the relationship is indirect can add AC, connecting B-E through other stations.


## Reference: Inspection Pair Transition Rules

For K1 (AB):
- Disconnected → add AB
- Direct → remove AB
- Indirect → add AC or BC

For K2 (CD):
- Disconnected → add CD
- Direct → remove CD
- Indirect → add CE or DE

For K3 (BE):
- Disconnected → add BE
- Direct → remove BE
- Indirect → add BD or ED