---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Track Presence Verification**: Confirm the track exists in the pre-action state for the key's inspection_pair before modification.
2. **Button-Track Mapping**: Each button (K1=AB, K2=CD, K3=BE) directly affects its assigned track. Only modify tracks explicitly in inspection_pairs.
3. **Toggling Behavior**: Pressing a button toggles the presence of its assigned track: add if absent, remove if present.
4. **Inspection Pair Handling**: Verify the pair's current connection type (direct/indirect/disconnected) before action. Remove non-pair tracks to simplify connectivity.
5. **Key-Driven Track Editing**: Prioritize tracks in inspection_pairs. Add required tracks (AB, CD, BE) and remove redundant ones (BD, DE).
6. **Sequential Key Processing**: Use K1→K2→K3 sequence for incremental adjustments. Verify state after each key press.
7. **State Verification**: After each action, check track presence, connection type, and ensure no unintended modifications.
8. **Iterative Adjustment**: Adjust tracks step-by-step to align with goal state. Remove redundant tracks not in inspection_pairs.


## Reference: Transition Rule Evidence

### Pair Verification
- K1:AB → Check AB's presence before toggling
- K2:CD → Ensure CD is the target track
- K3:BE → Toggle BE based on current state

### Toggle Logic
- If BE is absent, pressing K3 adds it
- If BE is present, pressing K3 removes it

### Example: K3 (BE)
- If BE is present, remove it
- If BE is absent, add it
- Never modify DE or CD when pressing K3