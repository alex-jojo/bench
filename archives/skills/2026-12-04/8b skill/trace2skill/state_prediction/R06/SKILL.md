# Complete skill directory

## File SKILL.md

---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Effect Isolation
- Only the track between the button's assigned stations (e.g., K2 toggles CD) should be modified. No other tracks may be added/removed.

### Pre-Action State Check
- Verify the current presence of the target track before pressing. If present, the action removes it; if absent, it adds it. Unrelated tracks must remain unchanged.

### Button-Track Mapping
Each button toggles its assigned track (K1=AB, K2=CD, K3=BE). Always verify the exact track pair from inspection_pairs before pressing.

### Connection Assessment
After toggling, check:
1. **Direct**: Track exists between stations
2. **Indirect**: Path exists via other stations
3. **Disconnected**: No path exists

### Track Validation
After any action, confirm:
1. The inspected track (from inspection_pairs) is toggled
2. All goal tracks are present
3. No extraneous tracks exist

### Button-Track Verification
- Confirm each button press toggles **only** the track in `inspection_pairs` (e.g., K1 modifies AB, K3 modifies BE)
- Cross-check inspection_pairs before acting; misassociating keys with tracks (e.g., K3 for AD) causes critical failures

### Goal Track Protection
- Avoid removing tracks in the goal state unless explicitly required
- Ensure all goal tracks remain present after each action; indirect removals are not allowed
- Verify all goal tracks are controllable by available buttons; uncontrolled tracks make goals unachievable
- After each action, validate that no required tracks were removed through indirect effects

### Strategic Guidelines
1. **Prioritize goal tracks**: Add/remove tracks directly involved in the target state first (e.g., press K1 for AB).
2. **Iterative simplification**: Remove non-essential tracks (e.g., AC/AD) via irrelevant buttons (e.g., K2) to reduce complexity.
3. **Sequential presses**: Apply button presses in a controlled order (e.g., K2 → K3 → K1) to build toward the goal state.
4. **State verification**: Confirm the map's current configuration before action to prevent accidental modifications.
5. **Button consistency**: K1 toggles AB, K2 toggles CD, K3 toggles BE. Always validate alignment with inspection_pairs.

### Key Strategies
- **Targeted Track Toggling**: Buttons (e.g., K1-K3) add/remove tracks between their assigned pairs (AB, CD, BE). Always verify pre-action state via inspection_pairs.
- **Goal-Centric Iteration**: Prioritize adding tracks in the goal state while removing non-essential ones incrementally to conserve action budget.
- **State-Aware Adjustments**: Re-press buttons to confirm/remove tracks if the map state deviates from the goal. Avoid modifying tracks not explicitly referenced in inspection_pairs.

### Optimal Action Strategies
1. **Incremental Connectivity**: Build paths step-by-step, ensuring valid intermediate states (e.g., add AB, then CD, then BE).
2. **Inspection Pair Validation**: Confirm the relationship (direct/indirect/disconnected) of the pair before pressing to avoid unintended disconnections.
3. **Toggle-Based Refinement**: Use buttons to systematically adjust the map, leveraging their consistent effects across states.

**Critical Check**: Always align actions with the goal state and verify pre-action relationships to prevent failures.


## Reference: Transition Rule Evidence

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of correct/incorrect track modifications.

## File references/transition-rule-evidence.md

### Correct Action
Pressing K1 (AB) adds/removes **only** the AB track. Other tracks (CD, BE, etc.) remain unchanged.

### Incorrect Action
Adding CD when K1 is pressed violates the inspection_pairs mapping. Always verify the exact track affected by the button.

