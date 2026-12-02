---
name: state-prediction-p02-h13
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with Reused Toggle Operation
---

# Skill: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific cell toggling rules using a shared toggle operation for consistent state transitions.

## When to Use
- When handling cell clicks with glyphs g1, g2, or g3
- When applying value-dependent toggle logic with neighbor interactions

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's value** (0 or 1) **before** the click.
3. **Apply the rule** for the glyph and value:
   - **g1**: [reuse skill: toggle-cell | when: clicking g1 cell | provides: toggle cell]. If the original value is 1, toggle the right neighbor.
   - **g2**: [reuse skill: toggle-cell | when: clicking g2 cell | provides: toggle cell].
   - **g3**: [reuse skill: toggle-cell | when: clicking g3 cell | provides: toggle cell]. If the original value is 1, toggle the right neighbor.
4. **Simultaneously update** all affected cells using the **original board state** (before the click).
5. **Clip at boundaries** (e.g., no right neighbor for rightmost cells).

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells are toggled as per glyph-specific rules
- Validate that all updates occur simultaneously using the original state

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and specified neighbors are modified

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- Right neighbors are toggled if the original value was 1
- All other cells remain in their original state
