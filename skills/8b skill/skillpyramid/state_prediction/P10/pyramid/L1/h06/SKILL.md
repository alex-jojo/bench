---
name: state-prediction-p10-h06
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with Toggle Reuse
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules to a board state using a reusable toggle operation for clicked cells.

## When to Use
- When applying transition rules for glyphs g1, g2, and g3
- As a specialized skill for board state updates with glyph-specific behavior

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click
- A reference to the `toggle-clicked-cell` skill for core operations

## Workflow
1. Identify the clicked cell's glyph
2. [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: core toggle operation]
3. For **g1** and **g2**:
   - Apply the toggled value from step 2 directly to the cell
4. For **g3**:
   - Apply the toggled value from step 2 to the cell
   - Toggle the left neighbor (if exists) using original values
   - Toggle the right neighbor (if exists) using original values
5. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure g1/g2 cells show no neighbor changes
- Verify g3 cells toggle themselves and adjacent neighbors as specified

## Constraints / Guardrails
- Neighbor interactions are only applied for g3
- Boundary cells ignore non-existent neighbors
- All operations use the original board state for simultaneous updates

## Output
The updated board state with glyph-specific transitions applied
