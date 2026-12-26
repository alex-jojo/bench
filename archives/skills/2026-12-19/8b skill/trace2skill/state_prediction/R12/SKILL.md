---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Specificity & Verification
- **Exact Track Modification**: Each button (K1-K3) exclusively toggles its designated inspection pair track (AB, CD, BE). No other tracks may be added/removed.

### Inspection Pair Handling
- **Direct**: Remove redundant tracks not in the goal configuration; verify edits align with goal progress.
- **Indirect**: Add tracks that bridge toward goal alignment without direct connection (e.g., K3 adds AD to enable BD via B).
- **Disconnected**: Create essential links enabling future pathways (e.g., K1 adds AE/AB despite inspecting AB).

### Pre-Press Evaluation
1. **Check relationship**: Determine if the inspection pair is *direct*, *indirect*, or *disconnected*.
2. **Button effect**: Apply edits based on the relationship:
   - *Disconnected*: Add a track connecting one station to the network via existing paths (indirect).
   - *Direct*: Remove redundant tracks (e.g., CD/BE) if no longer needed for connectivity.
   - *Indirect*: Maintain existing routes; modify only if creating new direct connections.
3. **Validate**: Ensure edits preserve network integrity (no isolated stations) and align with the goal state.

### Dynamic Adaptation
- **Prioritize indirect connections** for disconnected pairs to avoid unnecessary direct tracks.
- **Remove direct tracks** only when redundant (e.g., after indirect paths exist).
- **Button consistency**: Buttons may toggle tracks unrelated to their inspection pair (e.g., K1 adds AE/AB). Always verify actual effects.

### Goal Track Preservation
- Maintain all goal tracks throughout the sequence unless explicitly removed by an inspection pair.
- If a track is removed, justify it via the inspection pair's relationship (e.g., K3: BE cannot remove CE).

### Budget Monitoring
- Reserve critical track additions (e.g., CE, BE) for later steps to avoid budget exhaustion.
- Track remaining actions to prioritize essential modifications.

### Verification Protocol
1. Pre-action check: Confirm the inspection pair's track exists/absents in the current state.
2. Action execution: Toggle **only** the inspection pair's track (e.g., K1 modifies AB, K2 modifies CD, K3 modifies BE).
3. Post-action validation: Ensure the inspection pair's track state matches the expected change (addition/removal). Violations result in unintended track modifications (e.g., AE instead of AB).

### Incremental & Final State Checks
- Record and validate each state change after an action.
- Verify goal-critical tracks are not removed; re-add them immediately if deleted.
- After all actions, ensure the track set **exactly matches the goal**. Remove extraneous tracks (e.g., CD) not in the goal.
