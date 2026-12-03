# Complete skill directory

## File SKILL.md

---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Alignment
1. **Verify inspection_pairs**: Each button toggles only its assigned track (e.g., K1 toggles AB). Confirm alignment before action execution.
2. **Immutable Tracks**: Only modify tracks listed in `inspection_pairs` (e.g., K3 affects BE, not CE). Revert unintended changes immediately.

### Pre-action Validation
- Check if goal tracks are covered by `inspection_pairs`. Flag impossible goals if critical tracks are missing.
- Confirm track presence/absence before toggling to ensure expected state transitions.

### Core Principles
- **Toggle Mechanics**: Buttons switch track presence (add if absent, remove if present) for their assigned pair. Pressing twice reverts the state.
- **Track Prioritization**: Add direct tracks from `inspection_pairs` first (e.g., K1=AB, K3=BE) to establish goal-aligned connections.
- **Iterative Toggling**: Apply actions sequentially to test intermediate states while maintaining existing routes.

### Post-action & Connectivity
1. **Validate Routes**: After each action, use BFS/DFS to check connectivity (direct/indirect/disconnected) between all station pairs.
2. **Track Verification**: Ensure no unintended modifications. Critical tracks must remain present unless explicitly targeted.
3. **Budgeted Changes**: Execute modifications step-by-step, tracking side effects. Adjust strategies based on state: remove redundant tracks or add unexpected ones if needed.

### Reference
See [transition-rule-evidence.md](references/transition-rule-evidence.md) for toggle mechanics and connection analysis examples.


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Correct Pattern
- Button K3 (BE) toggles only BE track. Verify presence/absence based on prior state.

### Incorrect Pattern
- Adding CE when K3 is pressed (misaligned inspection pair). Unintended track additions like BC persist in final state.

### Connectivity Examples
- **Direct**: Track exists (e.g., AB).
- **Indirect**: Connected via other tracks (e.g., A-C-D-B for AB).
- **Disconnected**: No path exists between stations.

