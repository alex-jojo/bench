---
name: state-prediction-p08-h06
description: |
  Skill for Instance P08 with glyph-specific transitions
---

# Skill for Instance P08

## Purpose
Applies glyph-specific transition rules to update the board state based on clicked cells, using a foundational toggle operation.

## When to Use
- When handling transitions for Instance P08 with glyph-specific rules
- As a composite skill combining base toggle operations with glyph-specific logic

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph and value
2. [reuse skill: toggle-cell-value | when: any glyph | provides: toggle clicked cell]
3. If the glyph is g3:
   a. Check if there's a cell to the right (within bounds)
   b. If yes, toggle that cell's value (using toggle-cell-value)
4. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected except for g3's right neighbor
- Validate boundary conditions for edge cells

## Constraints / Guardrails
- Only affects the clicked cell and its right neighbor for g3
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Simultaneous updates using original board state

## Output
- The updated board state with glyph-specific changes applied
