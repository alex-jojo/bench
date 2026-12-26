# Complete skill directory

## File SKILL.md

---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Track Verification
Before modifying any track:
1. Confirm the track's existence in the pre-press state
2. Ensure the button's inspection pair matches the target track

### Button-Track Mapping
Each button press exclusively toggles the track defined in inspection_pairs (e.g., K1=AB, K2=CD, K3=BE). No other tracks may be altered.

### Track Modification Protocol
1. **Pre-Press Verification**: Confirm the current presence/absence of the inspection pair's track before applying the action.
2. **State Enforcement**: If the track is absent, add it; if present, remove it. Always verify the final state includes all goal tracks.

### Relationship Determination
1. Check if the inspection pair's track exists directly (direct)
2. If not, check if stations are connected via other tracks (indirect)
3. If no route exists (even through other stations), mark as disconnected

### Button Action Rules
- **K1 (AB)**: Removes AB when present; adds AB when absent
- **K2 (CD)**: Adds CD when absent; removes CD when present
- **K3 (BE)**: Removes BE when present; adds BE when absent

**Note**: Always verify the current state of the target track before applying the action. K1's behavior may show unresolved effects in specific cases (e.g., indirect connections) but follows the inspection_pairs mapping by default.

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

## Transition Rules

### K1 (AB)
- Adds AB when absent
- Removes AB when present

### K2 (CD)
- Adds CD when absent
- Removes CD when present

### K3 (BE)
- Adds BE when absent
- Removes BE when present

*Derived from successful state transitions in H19.md*

