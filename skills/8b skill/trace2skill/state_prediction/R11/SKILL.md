# Complete skill directory

## File SKILL.md

---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-specific transition rules
- **K1 (AB)**: Toggles AB directly; adds AB when disconnected, removes AB when direct
- **K2 (CD)**: Toggles CD directly; removes AD when CD is direct, adds CD when disconnected
- **K3 (BE)**: Toggles BE directly; adds AE when BE is disconnected, removes BE when direct

### Button-Track Verification
1. **Direct Correlation**: Inspection pair (e.g., K3: BE) *exclusively* dictates the target track. Verify the track exists before removal; never assume indirect relationships (e.g., K2 ≠ DE or AD).
2. **Presence Check**: Confirm target track state (present/absent) before toggling to avoid invalid operations.
3. **Goal Track Preservation**: Never remove tracks in the goal (e.g., CD, BE) unless explicitly allowed. Final state must include all goal tracks.
4. **Final State Compliance**: Ensure all goal tracks are present after actions. Transient changes invalidate the final state.

### Verified Transition Patterns
- **K2 removes AD when CD is present** (H01 step 1)
- **K3 adds AE when BE is absent** (H01 step 2)
- **K1 removes AB if present, or CD if AB is absent** (H01 steps 3-4)

### State Verification
1. Check inspection pair track state (direct/disconnected) before action
2. Confirm indirect routes through other stations
3. For unresolved cases (e.g., K3 BE track), note potential log inconsistencies
4. Always verify the exact track modified by the action

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

## Transition Rule Examples

### K1 (AB) Behavior
- Adds AB when absent
- Removes AB when present

### K2 (CD) Behavior
- Toggles CD state
- Removes AD when CD is direct

### K3 (BE) Behavior
- Toggles BE directly
- Adds AE when BE is disconnected

Always verify the exact track modified by the action.

