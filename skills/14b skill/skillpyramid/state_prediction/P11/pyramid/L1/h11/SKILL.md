---
name: state-prediction-p11-h11
description: |
  Transition Rules for Glyphs g1, g2, g3 with Cell Toggle Reuse
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Define state transition rules for glyphs g1, g2, g3 based on their initial value (0 or 1) and apply core cell toggle operations via reuse.

## When to Use
When analyzing or simulating state changes for a 3×3 grid with glyphs g1, g2, g3 under click events.

## Inputs / Expected Context
- A 3×3 grid with cells containing values 0 or 1.
- Glyph assignments per cell (g1, g2, g3).
- A click event on a specific cell.

## Workflow
1. **Glyph g1**:
   - **When clicked on 1**: [reuse skill: cell-toggle | when: g1 cell value is 1 | provides: toggle cell value]
   - **When clicked on 0**: Flip the **left** and **below** neighbors (if within bounds). Inconsistencies in behavior may require additional data.
   
2. **Glyph g2**:
   - [reuse skill: cell-toggle | when: g2 cell clicked | provides: toggle cell value regardless of initial state]
   
3. **Glyph g3**:
   - **When clicked on 1**: [reuse skill: cell-toggle | when: g3 cell value is 1 | provides: toggle cell value]
   - **When clicked on 0**: No confirmed behavior. Apply only if further data indicates a pattern.

4. Apply all changes simultaneously using the original board state before the click.
5. Clip changes at grid boundaries and avoid triggering chained clicks.

## Verification
- For g1 and g3: Confirm toggling of the cell itself when applicable, and verify neighbor flips for g1 on 0.
- For g2: Ensure the cell toggles unconditionally.
- Validate that no unintended side effects occur (e.g., extra flips, boundary violations).

## Constraints / Guardrails
- Neighbor effects (e.g., g1 on 0) are not handled by the reused `cell-toggle` skill.
- Do not assume behavior for untested cases (e.g., g3 on 0).
- All changes must be applied simultaneously using the original board state.

## Output
A detailed description of state transitions for each glyph, with core cell toggling delegated to `cell-toggle` where applicable.
