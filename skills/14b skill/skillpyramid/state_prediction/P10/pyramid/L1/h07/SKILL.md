---
name: state-prediction-p10-h07
description: |
  Skill for Instance P10 using shared toggle operation
---

# Skill for Instance P10

## Purpose
Apply glyph-specific rules for Instance P10, leveraging a shared atomic toggle operation for g1 and g2 cells.

## When to Use
When executing steps for Instance P10, particularly when clicking g1, g2, or g3 cells with specific neighbor interaction patterns.

## Inputs / Expected Context
- A board state with cells labeled 0 or 1.
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).

## Workflow
1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Determine the original value** of the clicked cell (0 or 1) from the pre-click state.
3. **Apply the glyph-specific rule**:
   - **g1**: [reuse skill: toggle-clicked-cell-value | when: clicked cell is g1 | provides: toggle clicked cell only]
   - **g2**: [reuse skill: toggle-clicked-cell-value | when: clicked cell is g2 | provides: toggle clicked cell only]
   - **g3**: [reuse skill: toggle-clicked-cell-value | when: clicked cell is g3 | provides: toggle clicked cell only], then flip the left neighbor (if within bounds).
4. **Use the original board state** for all neighbor checks and updates.
5. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).

## Verification
- For g1 and g2: Confirm only the clicked cell's value has changed using the shared toggle operation.
- For g3: Confirm the clicked cell is toggled via the shared operation, and its left neighbor (if applicable) is flipped, while other cells remain unchanged.

## Constraints / Guardrails
- The shared toggle operation ([reuse skill: toggle-clicked-cell-value]) assumes no neighbor interactions and must not be used for g3.
- g3's rule explicitly includes left-neighbor flipping, which is not handled by the shared operation.
- Unresolved cases for g2 (original value 0) remain untested but follow the shared toggle logic.

## Output
- Updated board state with:
  - g1/g2 cells toggled individually (via shared operation).
  - g3 cells toggled with left-neighbor interaction (if applicable).
