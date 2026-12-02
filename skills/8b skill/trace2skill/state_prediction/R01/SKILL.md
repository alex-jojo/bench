# Complete skill directory

## File SKILL.md

---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Association
Buttons always toggle the exact track defined in `inspection_pairs` (e.g., K1 ↔ AB). Verify track existence before toggling to ensure correct addition/removal.

### Track Toggling Mechanics
Button presses invert track presence for inspection pairs (e.g., K3 toggles BE). Always verify pre/post-state for critical tracks.

### Button-Track Mapping
Use inspection_pairs: K1=AB, K2=CD, K3=BE. Only modify tracks explicitly referenced in actions.

### Preservation Rule
Tracks not in inspection pairs (e.g., DE) remain unchanged unless directly modified.

### Critical Verification Steps
1. Confirm inspection_pairs mapping matches the track being modified
2. Check if the track is in the goal before toggling
3. Validate connectivity for all goal pairs after each action
4. Add required tracks before removals to avoid blocking later steps
5. Prioritize removal of non-critical tracks (e.g., CD) first

### State Check Requirement
Always audit the final state to ensure all goal tracks exist. Remove tracks only if they are not in the goal or explicitly toggled by the action.

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

## Transition Rule Examples

### Example 1: K1 (AB) Press
- If AB is absent: Add AB
- If AB is present: Remove AB

### Example 2: K3 (BE) Press
- If BE is absent: Add BE (final step)
- If BE is present: Remove BE (only if not needed for goal)

### Key Principle
Always check the pre-action state of the inspected track before applying the button's effect.

## Common Failure Patterns
- **Incorrect Track Toggling**: Buttons affect only their assigned pair (e.g., K2 ↔ CD)
- **Required Track Removal**: Never remove goal tracks (e.g., AB)
- **Premature Removal**: Removing critical tracks disrupts indirect connections

## Debugging Checklist
1. Confirm inspection_pairs mapping matches the track being modified
2. Check if the track is in the goal before toggling
3. Verify all goal tracks exist in the final state
4. Validate connectivity after each action

