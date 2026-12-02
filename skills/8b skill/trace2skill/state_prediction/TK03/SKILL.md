# Complete skill directory

## File SKILL.md

---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1**: A and B
- **V2**: B and C
- **V3**: C and D

### Comparison Logic
Valve actions depend on relative levels of connected tanks:
- **HIGH** (left > right): Adjust based on valve-specific rules (e.g., V1 increases A, decreases B)
- **EQUAL** (left == right): No change
- **LOW** (left < right): Adjust to balance (e.g., V3 increases C when C < D)

### Effect Rules
- **V1 (A/B)**: If A > B, add 1 to A; if B > A, add 1 to B; else no change.
- **V2 (B/C)**: If B > C, add 1 to B; if C > B, add 1 to C; else no change.
- **V3 (C/D)**: If C > D, add 1 to C; if D > C, add 1 to D; else no change.

### Constraints
- Each valve (V1, V2, V3) must be opened **exactly once**.
- Clamp all tank levels to ≥0 after adjustments.
- Only modify tanks directly connected to the active valve.

- [valve-effects](valve-effects.md)### Validation
1. Verify only assigned tanks are modified.
2. Ensure changes align with comparison logic.
3. Confirm all levels ≥0 post-calculation.

- [valve-comparison-checklist](references/valve-comparison-checklist.md)


## File references/valve-comparison-checklist.md

## Key Checks for Valve Actions
1. Compare left and right tanks of the valve's assignment.
2. Apply fixed adjustments for HIGH/EQUAL/LOW states.
3. Ensure simultaneous changes to all affected tanks.
4. Clamp levels to ≥0 post-calculation.
5. Validate against expected state after each action.

## File valve-effects.md

## Valve Effects
- **V1 (A/B)**: When A=B, opening V1 increases A by 1 and decreases B by 1. When A<B, V1 increases A by 1. When A>B, V1 decreases A by 1.
- **V2 (B/C)**: When B=C, opening V2 increases B by 1 and decreases C by 1. When B<C, V2 increases B by 1. When B>C, V2 decreases B by 1.
- **V3 (C/D)**: When C=D, opening V3 decreases C by 1 (D remains). When C<D, V3 increases C by 1. When C>D, V3 decreases C by 1.

