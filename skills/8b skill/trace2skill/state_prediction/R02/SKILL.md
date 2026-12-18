---
name: r02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Comprehensive Validation Checklist
1. **Verify inspection pair track**: Confirm the button's inspection pair (e.g., K1=AB) matches the track being edited. Never modify tracks unrelated to the inspection pair.
2. **Check toggle behavior**: Pressing a button toggles only its assigned inspection pair. If the track exists, remove it; if absent, add it.
3. **Goal alignment**: Before toggling, confirm the inspection pair's track is explicitly required by the goal. Avoid removing tracks critical to the goal unless explicitly necessary.
4. **Preserve critical tracks**: Proactively remove non-goal tracks early to prevent unintended retention. Ensure goal-critical tracks (e.g., BE in K3) are not removed unless required by the action.
5. **Post-action verification**: After each action, confirm the track's presence/absence matches the expected state. Validate all non-target tracks remain unchanged and goal tracks are present at the end of the action budget.

### Button-Track Verification
1. **Mapping Consistency**: Confirm the button's inspection pair (e.g., K2 → CD) exactly matches the track being modified. Never alter tracks outside this pair (e.g., K3 must only affect BE, not DE).
2. **Pre-Action State Check**: Verify the target track's existence before applying the action to determine add/remove operation.
3. **Track Toggle Protocol**: If the track exists, remove it; if absent, add it. Validate the toggle outcome post-action.
4. **Goal Track Preservation**: Ensure all goal tracks remain present after the action. Removing non-target tracks (e.g., AD) violates state preservation requirements.

### Pre-action Evaluation
1. **Check inspection pair relationship**: Determine if the button's assigned pair (e.g., K1=AB) is direct (track exists), indirect (connected via other stations), or disconnected.
2. **Prioritize removals**: Eliminate tracks not in the goal state (e.g., AD, CE) to simplify the map.

### Inspection Pair Pre-Press Check
1. Classify the inspection pair's relationship (direct/indirect/disconnected) in the pre-press state.
2. For buttons adding tracks: if disconnected, add the track; if indirect, consider removing an intermediate track.
3. Note: Buttons may affect non-inspection tracks (e.g., K1 might add CD). Always verify post-action connectivity.

### Critical Connection Prioritization
Focus on adding tracks that directly contribute to the goal state. Prioritize tracks like BE and AB in steps where their inspection pairs are disconnected to reduce action budget usage.

### Pruning Redundancy
Systematically remove tracks not required for the goal state (e.g., CE, AD) to optimize the map toward the target configuration.

### Connectivity Strategy
- **Direct**: If the inspection pair's track is absent, adding it creates a direct connection.
- **Indirect**: Add intermediate tracks (e.g., BC) to enable paths through other stations when no direct route exists.

### Button Impact Flexibility
Buttons can modify tracks unrelated to their inspection pair. For example, pressing K1 (AB) might add CD. Always cross-check post-action states for unexpected changes.
