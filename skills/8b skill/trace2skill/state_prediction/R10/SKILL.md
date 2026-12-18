---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Compliance
- **Verification**: Cross-check `inspection_pairs` (e.g., K2 → CD) to confirm exact track for the pressed button. Validate pre-action state includes the inspection pair's track (e.g., K3 = BE). Ensure post-action changes affect only this track (e.g., K1 modifies AB, not AC/AD).
- **State-Dependent Action**: If track exists, removal eliminates it; if absent, addition creates it. Avoid altering unrelated tracks (e.g., BC/AC/AE) unless required by the goal.

### Workflow & Strategies
1. **Prioritize Removal**: Eliminate non-goal tracks first (e.g., AD) to simplify the map and reduce conflicts.
2. **Incremental Modification**: Add/removed tracks step-by-step (e.g., AB → BE → BC) to align with goal state while verifying intermediate connectivity.
3. **Toggle Inspection Pairs**: Press buttons to toggle their assigned tracks (e.g., K1=AB). Check current state before acting to determine addition/removal.
4. **Indirect Connectivity**: Use inspection pairs to influence non-direct edits (e.g., K3=BE to add AC for indirect routes).

### Validation & Warnings
- **Goal-Excluded Tracks**: Remove any track not present in the goal state (e.g., eliminate AE if not needed). Deviating introduces irrelevant tracks, wasting action budget.
- **Connectivity Check**: After each action, verify direct/indirect relationships (e.g., AB is direct; AC is indirect via BE). Do not assume indirect routes exist.
- **Iterative Toggling**: Press same button multiple times to refine the map (e.g., K2 pressed twice to remove/re-add CD).
- **Critical Track Caution**: Avoid removing tracks enabling multiple connections (e.g., BE might be essential for both AB and CD routes).
