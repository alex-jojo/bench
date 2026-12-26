---
name: state-prediction-p10-h17
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Purpose
Apply glyph-specific rules for toggling cells and neighbor interactions, reusing a base toggle operation for single-cell flips.

## When to Use
When executing actions on Instance P10's board, following glyph-specific rules for toggling and neighbor effects.

## Inputs / Expected Context
- A board state with cells labeled 0 or 1.
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **Check the original value** (0 or 1) of the clicked cell.
3. **Apply the rule** for the glyph and original value:
   - **g1 (0):** [reuse skill: toggle-clicked-cell-value | when: cell value is 0 | provides: flip cell only]
   - **g2 (1):** [reuse skill: toggle-clicked-cell-value | when: cell value is 1 | provides: flip cell only], then flip the **right neighbor** (if in bounds).
   - **g3 (0):** [reuse skill: toggle-clicked-cell-value | when: cell value is 0 | provides: flip cell only]
   - **g3 (1):** [reuse skill: toggle-clicked-cell-value | when: cell value is 1 | provides: flip cell only], then flip the **left neighbor** (if in bounds).
4. **Clip changes at board boundaries** (e.g., no effect for out-of-bounds neighbors).
5. **Update all cells simultaneously** based on the original board state to avoid chained effects.

## Verification
- Confirm that only the clicked cell's value has changed for cases using the shared toggle operation.
- Ensure no neighboring cells were modified for those cases.
- Validate neighbor interactions (g2 and g3 with value 1) follow the specified rules.

## Constraints / Guardrails
- Does not handle untested cases (g1 with value 1, g2 with value 0).
- Neighbor interaction rules (g2 and g3) are not delegated to shared skills.
- Assumes board boundaries are respected during neighbor operations.

## Output
- Updated board state with toggled cells and any applicable neighbor changes.
