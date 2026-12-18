---
name: state-prediction-p11-h17
description: |
  Skill for P11: Transition Rules for Glyphs g1, g2, and g3 with reusable toggle operation
---

# Skill for P11: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules to a 3x3 grid using a reusable toggle operation for clicked cells.

## When to Use
- When handling transition rules for glyphs g1, g2, and g3 in the P11 benchmark
- After identifying the clicked cell's glyph and original value

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The grid layout with 3 rows and 3 columns

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's original value** (0 or 1).
3. **Apply the base toggle** using [reuse skill: toggle-clicked-cell | when: glyph cell is clicked | provides: base toggle].
4. **Apply glyph-specific neighbor rules** based on the original value:
   - **g1:** If original value was 1, flip its down neighbor.
   - **g2:** No neighbor modifications.
   - **g3:** If right neighbor exists, flip it.
5. **Simultaneously update all affected cells** using the original board state.

## Verification
- Confirm the clicked cell's value has flipped via `toggle-clicked-cell`.
- Validate glyph-specific neighbor flips match the original value conditions.
- Ensure no unintended neighbor modifications occur.

## Constraints / Guardrails
- Must use the original board state for all updates
- Neighbor rules only apply to specified directions (down for g1, right for g3)
- No interactions for g2
- Applies only to 3x3 grid with glyphs g1/g2/g3

## Output
- The clicked cell's value is toggled (0↔1)
- Glyph-specific neighbor cells are flipped according to rules
- All other cells remain unchanged
