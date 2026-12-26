# Complete skill directory

## File SKILL.md

---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Strict Inspection Pair Enforcement

- **Exclusive Pair Mapping**: Each button press affects ONLY the track pair defined in `inspection_pairs` (K1→AB, K2→CD, K3→BE). No unrelated tracks may be modified.
- **Pre-Action Verification**: Before acting, explicitly confirm the button's assigned pair using `inspection_pairs`. Example: K1 always affects AB, K3 always affects BE.
- **State-Dependent Toggle**: Check if the assigned track exists in the pre-action state. Add if absent, remove if present. All other tracks remain unchanged.

### Toggle Execution Protocol

1. Identify the button's assigned pair from `inspection_pairs`
2. Validate the current state of the assigned track (direct, indirect, disconnected)
3. Apply the following rules:
   - **Direct Connection**: Remove the direct track (e.g., K3 removes BE if present)
   - **Indirect/Disconnected**: Add the direct track and remove redundant indirect paths (e.g., BD removed after AB added)
   - **Cascading Removal**: Unrelated tracks may be removed contextually (e.g., K3 removes AD when BE is toggled)
4. Leave all other tracks unchanged

### Goal-State Alignment

- **Removal-First Strategy**: Prioritize removing non-goal tracks before adding goal tracks (e.g., remove BC before adding AC).
- **Direct Connection Priority**: Add direct goal tracks (AB, AC) early to accelerate progress.
- **Iterative Adjustments**: Re-evaluate connectivity after each press. If goal not reached, adjust tracks connected to inspection pair stations in subsequent steps.

### Error Prevention & Validation

- **Strict Mapping Compliance**: Misapplying keys (e.g., K3→CD) is a critical error. Always verify `inspection_pairs` before modifying any state.
- **Post-Action Cross-Check**: Validate that only the assigned pair changed state (added/removed) while all others remain unchanged.
- **Goal Track Addition**: If a goal track is missing and the pair is disconnected, pressing the button adds the goal track (e.g., K1 adds AB).


See [references/inspection-pair-validation.md](references/inspection-pair-validation.md) for example mappings and failure cases where incorrect toggling occurred.


## File references/inspection-pair-validation.md

---
name: inspection-pair-validation
description: Examples of correct/incorrect inspection_pairs application
---

## Critical Validation Patterns

### ✅ Correct Application (Success Memory)
**Step 4 (K1 press):**
- Before: No AB track
- Action: K1 (AB)
- After: AB added (only AB changed)

### ❌ Incorrect Application (Failure Memory)
**Step 2 (K1 press):**
- Before: No AB track
- Action: K1 (AB)
- After: CE added (wrong track modified)

**Step 6 (K3 press):**
- Before: No BE track
- Action: K3 (BE)
- After: CD added (wrong track modified)

## Systemic Issue
Agent fails to consistently apply inspection_pairs when multiple tracks exist. Always verify the exact button-track mapping before modifying any state.

