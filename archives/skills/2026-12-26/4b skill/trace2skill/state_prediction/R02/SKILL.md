---
name: r02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Track Mapping
- K1 (AB): Always target track AB
- K2 (CD): Always target track CD
- K3 (BE): Always target track BE

### Inspection Pair Constraints
- Only tracks in inspection_pairs (AB, CD, BE) can be modified
- Pressing the same key toggles the presence of its paired track (add/remove)

### State Verification
- Verify the current state's track configuration before applying actions
- Ensure edits target only the inspection pair's track (e.g., K3 affects BE, not AE)

### Relationship Handling
- **Direct**: Add the track if missing; remove if present and not needed for goal.
- **Indirect**: Add a track to create direct connection; remove if creating cycles.
- **Disconnected**: Add tracks part of goal state (e.g., BC, BE, DE); remove non-goal tracks (e.g., AD).

### Goal Alignment
Prioritize tracks directly contributing to goal connectivity. Use iterative adjustments: add/remove tracks based on current state progress toward the goal.

### Budget Efficiency
Avoid redundant changes. Only modify tracks critical for reaching the goal within the action budget.

### Pre-Press Check
Check the pre-press relationship (direct/indirect/disconnected) of the inspection pair before action. Always verify intermediate configurations support long-term objectives.


## Reference: Track Validation

Use this reference when:
- Editing tracks requires checking existence
- Adding tracks must match the goal list
- Aligning edits with inspection pair states