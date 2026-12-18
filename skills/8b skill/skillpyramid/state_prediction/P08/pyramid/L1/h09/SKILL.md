---
name: state-prediction-p08-h09
description: |
  Skill for P08: Transition Rules for Glyphs g1, g2, g3 with core toggle operation
---

# Skill for P08: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific neighbor interactions after toggling the clicked cell's value using a shared operation.

## When to Use
- When a button is clicked and the task requires glyph-specific neighbor interactions
- After applying the core toggle operation to the clicked cell

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph and value
2. [reuse skill: toggle-cell-value | when: clicked cell is identified | provides: cell value toggle]
3. Apply glyph-specific neighbor rules:
   - **g1:** Flip down-right neighbor if clicked as 0
   - **g2:** Flip left neighbor (if exists) if clicked as 0
   - **g3:** Flip right neighbor if clicked as 0
4. Boundary Handling: Ignore non-existent neighbors
5. Simultaneous Updates: Apply all changes based on the original board state

## Verification
- Confirm the clicked cell's value has changed via toggle
- Ensure neighboring cells are modified according to glyph-specific rules
- Validate boundary conditions handle missing neighbors

## Constraints / Guardrails
- Only affects the clicked cell and its specified neighbors
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Requires prior toggle operation for the clicked cell

## Output
- The updated board state with toggled cell and glyph-specific neighbor changes
