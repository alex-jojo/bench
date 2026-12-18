---
name: state-prediction-p03-h07
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reused toggle-cell operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific toggle rules using a shared cell-toggling operation for buttons with glyphs g1, g2, and g3.

## When to Use
When handling transition rules for buttons with glyphs g1, g2, or g3 in a 3x3 grid, where toggling behavior depends on glyph type and position.

## Inputs / Expected Context
- The clicked button's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row and column)

## Workflow
1. **Identify Glyph:** Determine the glyph of the clicked button.
2. **Apply Rule:**
   - **g1:** 
     - [reuse skill: toggle-cell | when: clicked cell | provides: toggle cell]
     - Toggle the right neighbor (if within bounds).
   - **g2/g3:** 
     - [reuse skill: toggle-cell | when: clicked cell | provides: toggle cell]
     - Toggle the down_right neighbor (if within bounds) for g2.
     - Toggle the down_left neighbor (if within bounds) for g3.
3. **Simultaneous Update:** Apply changes to all affected cells using the original board state.

## Verification
Confirm the clicked cell's value has been toggled and any specified neighbors have been updated using the original board state.

## Constraints / Guardrails
- Only affects the clicked cell and explicitly specified neighbors.
- Neighbor toggles are applied based on glyph-specific rules.
- Applies simultaneously with other cell updates using the original board state.

## Output
The clicked cell and any specified neighbors have been toggled according to glyph-specific rules.
